"""Keep a local mirror of the model records and make the ArtifactData batch writes for it.

The mirror is a folder with the layout <collection>/<id>.json, the same as an ArtifactData export.
_state.json at its root holds the database version and the content hash of each record.

Usage:
  python sync.py versions <mirror> <coll/id=version> ...
      After an export: record the version of each record, from the list result.
  python sync.py writes <mirror>
      Print the batch writes for each record that changed since the last sync, in lists of 50
      at most. Deleted files become deletes. Saves the plan in _pending.json.
  python sync.py done <mirror>
      After each batch of the plan succeeded: update _state.json from _pending.json.
"""
import hashlib
import json
import os
import sys


def records(mirror):
    out = {}
    for coll in sorted(os.listdir(mirror)):
        cdir = os.path.join(mirror, coll)
        if coll.startswith("_") or not os.path.isdir(cdir):
            continue
        for name in sorted(os.listdir(cdir)):
            if name.endswith(".json") and not name.startswith("_"):
                path = os.path.join(cdir, name)
                with open(path, "rb") as f:
                    sha = hashlib.sha256(f.read()).hexdigest()
                out[f"{coll}/{name[:-5]}"] = (os.path.abspath(path).replace(os.sep, "/"), sha)
    return out


def load(mirror, name):
    path = os.path.join(mirror, name)
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(mirror, name, data):
    with open(os.path.join(mirror, name), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, sort_keys=True)


def cmd_versions(mirror, pairs):
    state, recs = load(mirror, "_state.json"), records(mirror)
    for pair in pairs:
        key, ver = pair.rsplit("=", 1)
        if key not in recs:
            sys.exit(f"No file for {key} in the mirror.")
        state[key] = {"version": int(ver), "sha": recs[key][1]}
    save(mirror, "_state.json", state)
    print(f"{len(pairs)} versions recorded.")


def cmd_writes(mirror):
    state, recs = load(mirror, "_state.json"), records(mirror)
    writes = []
    for key, (path, sha) in recs.items():
        old = state.get(key)
        if old and old["sha"] == sha:
            continue
        coll, doc = key.split("/")
        w = {"op": "set", "collection": coll, "doc_id": doc, "file_path": path}
        if old:
            w["if_version"] = old["version"]
        writes.append(w)
    for key, old in state.items():
        if key not in recs:
            coll, doc = key.split("/")
            writes.append({"op": "delete", "collection": coll, "doc_id": doc, "if_version": old["version"]})
    save(mirror, "_pending.json", {"writes": writes, "shas": {k: v[1] for k, v in recs.items()}})
    if not writes:
        print("No changes.")
        return
    for i in range(0, len(writes), 50):
        print(f"Batch {i // 50 + 1}:")
        print(json.dumps(writes[i:i + 50], ensure_ascii=False))


def cmd_done(mirror):
    state, pending = load(mirror, "_state.json"), load(mirror, "_pending.json")
    if not pending:
        sys.exit("No _pending.json. Run writes first.")
    for w in pending["writes"]:
        key = f"{w['collection']}/{w['doc_id']}"
        if w["op"] == "delete":
            state.pop(key, None)
        else:
            state[key] = {"version": w.get("if_version", 0) + 1, "sha": pending["shas"][key]}
    save(mirror, "_state.json", state)
    os.remove(os.path.join(mirror, "_pending.json"))
    print(f"{len(pending['writes'])} writes recorded.")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("versions", "writes", "done"):
        sys.exit(__doc__)
    cmd, mirror = sys.argv[1], sys.argv[2]
    if cmd == "versions":
        cmd_versions(mirror, sys.argv[3:])
    elif cmd == "writes":
        cmd_writes(mirror)
    else:
        cmd_done(mirror)
