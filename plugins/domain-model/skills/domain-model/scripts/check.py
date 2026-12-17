"""Checks a domain model that is stored as JSON records.

Usage: python check.py <dir> [--stage N]

<dir> has one folder for each collection, with one file <id>.json for each record.
--stage N runs only the checks for the records that stages 0 to N write.
Without --stage, all checks run.

Prints one line for each problem ("ERROR <id>: ..." or "WARN <id>: ..."),
then a line with the counts. The exit code is 1 if there is an ERROR, else 0.
"""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

STAGE = {"model": 0, "questions": 0, "decisions": 0, "risks": 0, "deferred": 0, "usecases": 1,
         "neighbors": 2, "ports": 2, "keypoints": 2, "elements": 3, "terms": 3,
         "requirements": 5, "flows": 2}
PREFIX = {"usecases": "UC", "neighbors": "N", "ports": "P", "keypoints": "K",
          "elements": "E", "terms": "V", "requirements": "R", "flows": "F",
          "questions": "Q", "decisions": "D", "risks": "T", "deferred": "X"}
COLLECTION = {p: c for c, p in PREFIX.items()}
REFS = [("ports", "element", ["E"]),
        ("keypoints", "refs", ["R", "D", "Q"]),
        ("keypoints", "shape.traces", ["R", "D"]),
        ("elements", "links.to", ["E"]),
        ("elements", "usecases", ["UC"]),
        ("elements", "shape.traces", ["R", "D"]),
        ("neighbors", "usecases", ["UC"]),
        ("requirements", "element", ["E"]),
        ("requirements", "usecase", ["UC"]),
        ("flows", "usecase", ["UC"]),
        ("questions", "element", ["E"]),
        ("deferred", "element", ["E"]),
        ("decisions", "elements", ["E"]),
        ("risks", "decision", ["D"]),
        ("risks", "elements", ["E"])]
ITEM_STATES = ["proposed", "uncertain", "approved"]
STAGE_STATES = ["todo", "open", "approved", "reopened"]
REQUIREMENT_KINDS = ["behavior", "domain", "quality"]
DECISION_KINDS = ["architecture", "technology", "guideline"]
TAGS = ["sketch", "shape", "contract", "no-go"]
MARKS = ["done", "you", "plan", "none"]
ID_RE = re.compile(r"([A-Z]+)\d+")
TEXT_ID_RE = re.compile(r"\b(?:UC|[NPKEVRFQDTX])\d+\b")


class Report:
    def __init__(self):
        self.lines = []
        self.errors = self.warnings = 0

    def error(self, rid, text):
        self.lines.append(f"ERROR {rid}: {text}")
        self.errors += 1

    def warn(self, rid, text):
        self.lines.append(f"WARN {rid}: {text}")
        self.warnings += 1


class Model:
    def __init__(self, recs, last):
        self.recs, self.last = recs, last
        self.scope = {c for c, s in STAGE.items() if s <= last}

    def items(self, coll):
        return list(self.recs.get(coll, {}).items()) if coll in self.scope else []


def one_of(choices):
    return ", ".join(choices[:-1]) + " or " + choices[-1]


def walk_strings(value, path=""):
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from walk_strings(item, f"{path}.{key}" if path else key)
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from walk_strings(item, f"{path}[{i}]")


def values_at(rec, path):
    values = [rec]
    for key in path.split("."):
        found = []
        for value in values:
            value = value.get(key) if isinstance(value, dict) else None
            if isinstance(value, list):
                found.extend(value)
            elif value not in (None, ""):
                found.append(value)
        values = found
    return values


def load(root, report):
    recs = {c: {} for c in STAGE}
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        if folder.name == "constraints":
            report.error("constraints", "the constraints collection is removed: move each item to requirements.")
            continue
        if folder.name not in STAGE:
            report.warn(folder.name, "this folder is not a known collection. The check ignores it.")
            continue
        for file in sorted(folder.glob("*.json")):
            try:
                data = json.loads(file.read_text(encoding="utf-8"))
            except ValueError as e:
                report.error(file.stem, f"{folder.name}/{file.name} is not valid JSON ({e}).")
                continue
            if not isinstance(data, dict):
                report.error(file.stem, f"{folder.name}/{file.name} is not a JSON object.")
                continue
            recs[folder.name][file.stem] = data
    return recs


def check_ref(m, report, src, field, value, prefixes):
    match = ID_RE.fullmatch(str(value))
    if not match or match[1] not in prefixes:
        report.error(src, f"{field} has {value}. It must be an ID that starts with {one_of(prefixes)}.")
        return
    target = COLLECTION[match[1]]
    # A target that a later stage writes can be absent at this stage.
    if target in m.scope and value not in m.recs[target]:
        report.error(src, f"{field} points to {value}, which does not exist.")


def check_ids(m, report):
    for coll, prefix in PREFIX.items():
        for rid, rec in m.items(coll):
            if rec.get("id") != rid:
                report.error(rid, f"the file is {rid}.json, but the id field is {rec.get('id')}.")
            if not re.fullmatch(prefix + r"\d+", rid):
                report.error(rid, f"an ID in {coll} must be {prefix} and a number.")


def check_refs(m, report):
    for coll, path, prefixes in REFS:
        for rid, rec in m.items(coll):
            for value in values_at(rec, path):
                check_ref(m, report, rid, path, value, prefixes)
    for rid, rec in m.items("decisions"):
        source = str(rec.get("source", ""))
        if ID_RE.fullmatch(source):
            check_ref(m, report, rid, "source", source, ["UC", "Q", "R"])


def check_coverage(m, report):
    if not {"elements", "usecases", "ports"} <= m.scope:
        return
    elements = dict(m.items("elements"))
    used = set()
    for rid, e in elements.items():
        used.update(e.get("usecases") or [])
        if e.get("mark") != "none" and not e.get("usecases"):
            report.error(rid, "this element has no use case.")
    for rid, _ in m.items("usecases"):
        if rid not in used:
            report.error(rid, "no element uses this use case.")
    in_ports = set()
    for rid, p in m.items("ports"):
        if not p.get("element"):
            report.error(rid, "this port has no element.")
        elif p.get("dir") == "in":
            in_ports.add(p["element"])
    linked = {to for rid, e in elements.items() for to in values_at(e, "links.to") if to != rid}
    for rid, e in elements.items():
        if e.get("side") == "input" and rid not in in_ports | linked:
            report.warn(rid, "this input element has no in-port and no link from another element.")


def check_neighbors(m, report):
    if "neighbors" not in m.scope:
        return
    used = {uc for _, n in m.items("neighbors") for uc in n.get("usecases") or []}
    for rid, _ in m.items("usecases"):
        if rid not in used:
            report.warn(rid, "no neighbor has this use case.")


def check_summaries(m, report):
    for rid, e in m.items("elements"):
        words = len(str(e.get("summary", "")).split())
        if words > 8:
            report.warn(rid, f"the summary has {words} words. Use 8 words or fewer.")


def check_marks(m, report):
    if "questions" not in m.scope:
        return
    elements = dict(m.items("elements"))
    asked = {}
    for qid, q in m.items("questions"):
        if q.get("state") == "open" and q.get("element"):
            asked.setdefault(q["element"], []).append(qid)
    for rid, e in elements.items():
        if e.get("mark") == "you" and rid not in asked:
            report.error(rid, "the mark is 'you', but no open question names this element.")
    for eid, qids in asked.items():
        mark = elements.get(eid, {}).get("mark")
        if eid in elements and mark not in ("you", "none"):
            for qid in qids:
                report.warn(qid, f"this open question names {eid}, but the mark of {eid} is {mark!r}, not 'you'.")


def check_port_sides(m, report):
    elements = dict(m.items("elements"))
    for rid, p in m.items("ports"):
        side = elements.get(p.get("element"), {}).get("side")
        if (p.get("dir"), side) in {("out", "input"), ("in", "output")}:
            report.warn(rid, f"this {p['dir']} port goes to {p['element']}, which has side {side!r}.")


def check_reachability(m, report):
    if m.last < 6:
        return
    elements = {rid: e for rid, e in m.items("elements") if e.get("mark") != "none"}
    ends = {p.get("element") for _, p in m.items("ports") if p.get("dir") == "out"}
    for rid, p in m.items("ports"):
        start = p.get("element")
        if p.get("dir") != "in" or start not in elements:
            continue
        seen, todo = set(), [start]
        while todo:
            eid = todo.pop()
            if eid in seen or eid not in elements:
                continue
            seen.add(eid)
            todo.extend(values_at(elements[eid], "links.to"))
        if not seen & ends:
            report.warn(rid, f"no out-port element can be reached from {start} through the element links.")


def check_text_ids(m, report):
    known = {rid for recs in m.recs.values() for rid in recs}
    for coll in sorted(m.scope):
        for rid, rec in m.items(coll):
            if (coll, rid) == ("model", "context"):
                continue
            for path, text in walk_strings(rec):
                # Code can contain names such as E2 or T1 that are not record IDs.
                if path in ("id", "shape.src") or (coll, path) in (("flows", "src"), ("flows", "diagram")):
                    continue
                # A value that is only an ID is a relation, and check_refs checks it.
                if ID_RE.fullmatch(text):
                    continue
                for token in sorted(set(TEXT_ID_RE.findall(text)) - known):
                    report.warn(rid, f"{path} names {token}, but no record has this ID.")


def check_requirements(m, report):
    for rid, rec in m.items("requirements"):
        words = len(re.findall(r"\b(?:SHALL|MUST)\b", rec.get("statement", "")))
        if words == 0:
            report.error(rid, "the statement has no SHALL or MUST.")
        elif words > 1:
            report.warn(rid, f"one behavior per statement. The statement has {words} SHALL or MUST words.")
        scenarios = rec.get("scenarios") or []
        if not scenarios:
            report.error(rid, "there is no scenario. Write one at minimum.")
        for i, s in enumerate(scenarios, 1):
            label = f"scenario {i}"
            if not s.get("name"):
                report.error(rid, f"{label} has no name.")
            if not s.get("when"):
                report.error(rid, f"{label} has no when.")
            if not isinstance(s.get("then"), list) or not s["then"]:
                report.error(rid, f"{label} has no then result.")
        for field in ("element", "usecase"):
            if not rec.get(field):
                report.error(rid, f"a requirement needs a {field}.")
        if rec.get("kind", "behavior") not in REQUIREMENT_KINDS:
            report.error(rid, f"kind is {rec.get('kind')!r}. Use {one_of(REQUIREMENT_KINDS)}. "
                              "A technology choice is a decision.")


def check_shapes(m, report):
    for coll in ("keypoints", "elements"):
        for rid, rec in m.items(coll):
            shape = rec.get("shape")
            if not shape:
                continue
            tag = shape.get("tag")
            if tag is None:
                report.warn(rid, "the shape has no tag, so it is a sketch.")
                tag = "sketch"
            elif tag not in TAGS:
                report.error(rid, f"the shape tag is {tag!r}. Use {one_of(TAGS)}.")
            if tag == "contract" and not shape.get("traces"):
                report.error(rid, "a contract shape needs at least one trace.")


def check_terms(m, report):
    terms = m.items("terms")
    names = Counter(str(t.get("term", "")).casefold() for _, t in terms)
    for rid, t in terms:
        if names[str(t.get("term", "")).casefold()] > 1:
            report.error(rid, f"the term {t.get('term')} is in more than one record.")
    for tid, t in terms:
        for word in t.get("avoid") or []:
            pattern = re.compile(r"\b" + re.escape(word) + r"\b", re.IGNORECASE)
            for coll in sorted(m.scope):
                for rid, rec in m.items(coll):
                    # model/context is raw owner text and the agent never edits it.
                    if (coll, rid) in {("terms", tid), ("model", "context")}:
                        continue
                    for path, text in walk_strings(rec):
                        # Two terms can avoid the same word.
                        if coll == "terms" and path.startswith("avoid"):
                            continue
                        if pattern.search(text):
                            report.warn(rid, f"{path} uses {word!r}. Use the term {t.get('term')!r} ({tid}).")


def check_names(m, report):
    names = Counter(e.get("name") for _, e in m.items("elements"))
    for rid, e in m.items("elements"):
        if names[e.get("name")] > 1:
            report.error(rid, f"the element name {e.get('name')!r} is not unique.")


def check_questions(m, report):
    open_count = 0
    for rid, q in m.items("questions"):
        state = q.get("state")
        if state == "open":
            open_count += 1
            if not q.get("default"):
                report.error(rid, "an open question needs a default.")
        elif state == "closed":
            if not q.get("answer"):
                report.error(rid, "a closed question needs an answer.")
        elif state == "accepted":
            if not q.get("default"):
                report.error(rid, "an accepted question needs a default.")
        else:
            report.error(rid, f"state is {state!r}. Use open, closed or accepted.")
    if open_count > 10:
        report.warn("questions", f"{open_count} questions are open. Close some before the next stage.")


def check_stages(m, report):
    if "model" not in m.scope:
        return
    meta = m.recs["model"].get("meta")
    if meta is None:
        report.error("meta", "model/meta.json is missing.")
        return
    stages = meta.get("stages") or {}
    for key in map(str, range(8)):
        if stages.get(key) not in STAGE_STATES:
            report.error("meta", f"stage {key} is {stages.get(key)!r}. Use {one_of(STAGE_STATES)}.")
    first_open = next((k for k in range(8) if stages.get(str(k)) != "approved"), None)
    if first_open is not None:
        for k in range(first_open + 1, 8):
            if stages.get(str(k)) == "approved":
                report.warn("meta", f"stage {k} is approved, but stage {first_open} is not approved.")


def check_values(m, report):
    for coll in ("usecases", "terms", "requirements"):
        for rid, rec in m.items(coll):
            if "state" in rec and rec["state"] not in ITEM_STATES:
                report.error(rid, f"state is {rec['state']!r}. Use {one_of(ITEM_STATES)}.")
    rules = [("elements", "mark", MARKS),
             ("elements", "side", ["input", "middle", "output"]),
             ("ports", "dir", ["in", "out"])]
    for coll, field, choices in rules:
        for rid, rec in m.items(coll):
            if rec.get(field) not in choices:
                report.error(rid, f"{field} is {rec.get(field)!r}. Use {one_of(choices)}.")
    for rid, rec in m.items("decisions"):
        if rec.get("kind", "architecture") not in DECISION_KINDS:
            report.error(rid, f"kind is {rec.get('kind')!r}. Use {one_of(DECISION_KINDS)}.")
        for i, x in enumerate(rec.get("alternatives") or []):
            if not isinstance(x, dict) or not all(str(x.get(k, "")).strip() for k in ("option", "reason")):
                report.error(rid, f"alternatives[{i}] needs option and reason.")
        if "risks" in rec:
            report.error(rid, "risks is not a decision field. Write each risk as a risks record.")
    for rid, rec in m.items("risks"):
        if not str(rec.get("title", "")).strip() or not str(rec.get("mitigation", "")).strip():
            report.error(rid, "a risk needs title and mitigation.")
    for rid, rec in m.items("flows"):
        if rec.get("area") not in ("outside", "inside"):
            report.error(rid, f"area is {rec.get('area')!r}. Use outside or inside.")
        if bool(str(rec.get("src", "")).strip()) == bool(str(rec.get("diagram", "")).strip()):
            report.error(rid, "a flow needs src (a call stack) or diagram (Mermaid), not both and not none.")
    meta = m.recs.get("model", {}).get("meta") or {}
    for old in ("situation", "expectations"):
        if old in meta:
            report.error("meta", f"{old} is removed. Use goals and priorities.")
    if "out" in (meta.get("idea") or {}):
        report.error("meta", "idea.out is removed. Put a topic for a later version in deferred.")
    if len(meta.get("priorities") or []) > 3:
        report.warn("meta", "priorities has more than 3 qualities. Keep the top 3.")


CHECKS = [check_ids, check_refs, check_coverage, check_neighbors, check_summaries,
          check_marks, check_port_sides, check_reachability, check_requirements,
          check_shapes, check_terms, check_text_ids, check_names, check_questions,
          check_stages, check_values]


def main():
    parser = argparse.ArgumentParser(description="Check a domain model that is stored as JSON records.")
    parser.add_argument("dir", type=Path)
    parser.add_argument("--stage", type=int, choices=range(8), metavar="N")
    args = parser.parse_args()
    if not args.dir.is_dir():
        parser.error(f"{args.dir} is not a folder.")
    report = Report()
    recs = load(args.dir, report)
    model = Model(recs, 7 if args.stage is None else args.stage)
    for check in CHECKS:
        check(model, report)
    for line in report.lines:
        print(line)
    print(f"{report.errors} errors, {report.warnings} warnings.")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
