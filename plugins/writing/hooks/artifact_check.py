"""House style checks for HTML artifacts. Hook entry points for the writing plugin.

Modes (first argument):
  pre   PreToolUse on a publish. Lints the page. Denies the publish with a fix order when the
        lint finds failures. Warns (allows) when the lint cannot run, for edit_version, and
        after 3 denies of the same page.
  post  PostToolUse on a publish. Tells the session to start the reviewer agent.
  stop  Stop. Blocks the end of the turn while a denied page has no passed publish.
  compact  SessionStart after a compaction. Prints the compact context, and marks the session, so
        that the first publish after it is denied once with an order to read the rules again.

The script never blocks because of its own error: each error becomes a warning.
State: one JSON file for each session in the plugin data folder (CLAUDE_PLUGIN_DATA), or else
in the temp folder.
"""
import hashlib, html.parser, json, os, re, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
STARTER = os.path.join(HERE, '..', 'skills', 'writing', 'starter.html')
MAX_DENY = 3        # denies of one page before the lint only warns
MAX_STOP = 2        # stop blocks for one page before the turn can end
EXEMPT = re.compile(r'<meta\s+name=["\']writing["\']\s+content=["\']exempt["\']', re.I)
PUBLISH = ('Artifact', 'mcp__claude-artifacts__publish_files', 'mcp__claude-artifacts__publish_version')
EDIT = 'mcp__claude-artifacts__edit_version'
DATA = os.path.join(os.environ.get('CLAUDE_PLUGIN_DATA') or tempfile.gettempdir(), 'claude-writing-check')
EXTRA_CLASSES = {'mermaid', 'tree'}  # classes that a library reads, not the starter CSS
SKILL = os.path.normpath(os.path.join(HERE, '..', 'skills', 'writing'))
COMPACT = os.path.join(HERE, 'context', 'session-compact.json')
REVIEW_STEPS = ('When the findings come: for each finding, read the full component that holds it and fix the cause there. '
                'Fix all findings, do "Before you publish" (artifacts.md), then publish one time. '
                'If the findings are only nits, fix them with no new review, or keep them for the next change. '
                'If a finding is not correct, ask the user about it.')


def out(obj):
    sys.stdout.write(json.dumps(obj))
    sys.exit(0)


def context(event, text):
    out({'hookSpecificOutput': {'hookEventName': event, 'additionalContext': text}})


# ---------- state ----------

def state_path(data):
    sid = re.sub(r'[^\w-]', '', str(data.get('session_id') or 'none'))
    folder = DATA
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, sid + '.json')


def load_state(data):
    try:
        with open(state_path(data), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_state(data, state):
    with open(state_path(data), 'w', encoding='utf-8') as f:
        json.dump(state, f)


# ---------- page source ----------

def page_of(tool, inp):
    """Return (key, html, path) for a publish, or None when the call publishes no page."""
    if tool == 'Artifact':
        if inp.get('action') != 'publish' or not inp.get('file_path'):
            return None
        path = inp['file_path']
        return inp.get('slug') or inp.get('url') or path, read(path), path
    if tool.endswith('publish_files'):
        entry = next((f for f in inp.get('files') or [] if f.get('as') == 'index.html' and f.get('path')), None)
        if not entry:
            return None
        return inp.get('slug') or entry['path'], read(entry['path']), entry['path']
    if tool.endswith('publish_version'):
        return inp.get('slug') or 'new:' + hashlib.sha1(inp.get('content', '')[:200].encode()).hexdigest(), inp.get('content', ''), None
    return None


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


# ---------- lint ----------

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
STYLE_BAD = re.compile(r'#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|\bfont|(?<![-\w])color\s*:|\d+(\.\d+)?(px|em|rem)\b')
LIST_OK = {'card', 'note', 'body', 'rec', 'box', 'tnote'}
CELL_WORDS = 8  # documents.md, "Limits": a table cell is a fragment of 8 words maximum


class Walker(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.fail, self.classes, self.tabs, self.tab_names = [], [], set(), 0, []
        self.groups = []  # the number of sub-tabs of each sub-tab row
        self.in_tabbtn = False
        self.cell = None  # [line, text] of the open table cell

    def line(self):
        return self.getpos()[0]

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get('class') or '').split())
        self.classes |= {(c, self.line()) for c in cls}
        style = a.get('style')
        if style and STYLE_BAD.search(style):
            self.fail.append((self.line(), f'Inline style with a color, a font or a size: style="{style}". Use a class of the starter.'))
        anc = [c for _, cs in self.stack for c in cs]
        if tag == 'pre' and 'cb' not in anc and 'mermaid' not in cls:
            self.fail.append((self.line(), 'A <pre> outside a code block. Put code in a .cb block (artifacts.md, "Code block").'))
        if tag in ('ul', 'ol') and 'tree' not in cls and not (LIST_OK & set(anc)) and 'li' not in [t for t, _ in self.stack]:
            self.fail.append((self.line(), f'A bare <{tag}> in the page. Put the list in a card or a note, or use a table or a foldable list.'))
        if tag == 'nav' and 'subtabs' in cls:
            self.groups.append(0)
        if tag == 'button' and a.get('role') == 'tab':
            if 'subtabs' in anc and self.groups:
                self.groups[-1] += 1
            else:
                self.tabs += 1
            self.in_tabbtn = True
            self.tab_names.append('')
        if tag == 'td':
            self.cell = [self.line(), '']
        if tag not in VOID:
            self.stack.append((tag, cls))

    def handle_endtag(self, tag):
        if tag == 'button':
            self.in_tabbtn = False
        if tag == 'td' and self.cell:
            words = len(self.cell[1].split())
            if words > CELL_WORDS:
                text = ' '.join(self.cell[1].split()[:6])
                self.fail.append((self.cell[0], f'A table cell with {words} words: "{text} …". A cell has {CELL_WORDS} words maximum. Use a foldable list (artifacts.md, "Table").'))
            self.cell = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, d):
        if self.cell is not None:
            self.cell[1] += d
        if self.in_tabbtn:
            self.tab_names[-1] += d


def block(src, tag):
    m = re.search(rf'<{tag}>(.*?)</{tag}>', src, re.S)
    return m.group(1) if m else None


def norm(s):
    return '\n'.join(x.strip() for x in s.replace('\r', '').split('\n') if x.strip())


def lint(page):
    starter = read(STARTER)
    fails = []
    css, js = block(starter, 'style'), block(starter, 'script')
    styles = re.findall(r'<style[^>]*>(.*?)</style>', page, re.S)
    if not styles or norm(styles[0]) != norm(css):
        fails.append((0, 'The CSS is not the CSS of starter.html. Copy the <style> block of starter.html without changes.'))
    if len(styles) > 1:
        fails.append((0, f'{len(styles) - 1} more <style> blocks. The page uses only the starter CSS.'))
    scripts = re.findall(r'<script>(.*?)</script>', page, re.S)
    if not any(norm(s) == norm(js) for s in scripts):
        fails.append((0, 'The script is not the script of starter.html. Copy the <script> block of starter.html without changes.'))
    w = Walker()
    w.feed(page)
    fails += w.fail
    known = set(re.findall(r'\.([A-Za-z][\w-]*)', css)) | EXTRA_CLASSES
    seen = set()
    for c, ln in sorted(w.classes, key=lambda x: x[1]):
        if c not in known and c not in seen:
            seen.add(c)
            fails.append((ln, f'Class "{c}" is not in the starter CSS. Use the component of artifacts.md, "Which component".'))
    if w.tabs == 1:
        fails.append((0, '1 tab. A page with tabs has 2 tabs minimum.'))
    for n in w.groups:
        if n < 2:
            fails.append((0, f'A tab group with {n} sub-tabs. A group has 2 sub-tabs minimum (artifacts.md, "Tab group").'))
    for n in w.tab_names:
        if len(n.split()) > 2:
            fails.append((0, f'Tab name "{n.strip()}" has more than 2 words.'))
    return fails


def fix_order(path, fails):
    where = f'`{path}`' if path else 'the page source'
    lines = [f'- line {ln}: {msg}' if ln else f'- {msg}' for ln, msg in fails[:15]]
    if len(fails) > 15:
        lines.append(f'- and {len(fails) - 15} more')
    return ('House style lint: the page does not follow artifacts.md. The publish did not run.\n'
            + '\n'.join(lines)
            + f'\nFix each failure in {where} now, then publish again. Do not report the page as done before a publish passes. '
            'If this page is not a work page (a game, an app, an occasion page, a shell page of a data-driven type), '
            'add <meta name="writing" content="exempt"> and publish again.')


# ---------- modes ----------

def pre(data):
    tool, inp = data.get('tool_name', ''), data.get('tool_input') or {}
    if tool == EDIT:
        context('PreToolUse', 'House style lint: edit_version sends only changed text, so the lint cannot check the page. '
                'Use only components of artifacts.md in the new text.')
    try:
        found = page_of(tool, inp)
    except OSError as e:
        context('PreToolUse', f'House style lint could not read the page ({e}). Examine it against artifacts.md yourself.')
    if not found:
        sys.exit(0)
    key, page, path = found
    if EXEMPT.search(page):
        sys.exit(0)
    state = load_state(data)
    if state.pop('compacted', False):
        save_state(data, state)
        out({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                    'permissionDecisionReason': 'House style: the context was compacted, so the text of the rules is gone. '
                                    f'The publish did not run. Read `artifacts.md` and `starter.html` in `{SKILL}` now. '
                                    'Then do "Before you publish" (artifacts.md) on each changed component, and publish again.'}})
    fails = lint(page)
    pages = state.setdefault('pages', {})
    rec = pages.setdefault(key, {'denies': 0, 'stops': 0})
    rec['path'] = path
    if not fails:
        rec.update(result='pass', denies=0, stops=0)
        save_state(data, state)
        sys.exit(0)
    rec['denies'] += 1
    if rec['denies'] > MAX_DENY:
        rec['result'] = 'gave-up'
        save_state(data, state)
        context('PreToolUse', f'House style lint: the page failed {MAX_DENY} times, so this publish goes through. '
                'Tell the user which rules still fail, and why:\n' + '\n'.join(m for _, m in fails[:15]))
    rec['result'] = 'fail'
    save_state(data, state)
    out({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                'permissionDecisionReason': fix_order(path, fails)}})


def post(data):
    tool, inp = data.get('tool_name', ''), data.get('tool_input') or {}
    if tool == EDIT and inp.get('slug'):
        context('PostToolUse', 'House style review: read the page of artifact `' + inp['slug'] + '` with read_artifact, '
                'save it to a file, then start the `writing:artifact-reviewer` agent in the background for that file, '
                f'with the skill folder `{SKILL}`. Tell it to review each changed component in full. '
                'If this edit only fixes nits of the last review, start no review. '
                'If a review of this page still runs, start no other. ' + REVIEW_STEPS)
    found = page_of(tool, inp) if tool in PUBLISH else None
    if not found:
        sys.exit(0)
    key, page, path = found
    if EXEMPT.search(page):
        sys.exit(0)
    review = os.path.join(DATA, 'reviewed',
                          hashlib.sha1(key.encode()).hexdigest()[:16] + '.html')
    prev = (f' The last reviewed copy is `{review}`: use the diff to find the changed components, '
            'and review each changed component in full (the card, section, table or foldable item), not only the changed lines.'
            if os.path.exists(review) else ' No earlier review: review the full page.')
    src = f'the page file `{path}`' if path else 'the page (read it with read_artifact)'
    context('PostToolUse', 'House style review: start the `writing:artifact-reviewer` agent in the background for '
            f'{src}, artifact `{key}`.{prev} Give it the reviewed-copy path `{review}` '
            f'and the skill folder `{SKILL}`. '
            'If this publish only fixes nits of the last review, start no review. '
            'If a review of this page still runs, start no other; when it ends, start one review for all later changes. ' + REVIEW_STEPS)


def stop(data):
    state = load_state(data)
    open_pages = [(k, r) for k, r in state.get('pages', {}).items() if r.get('result') == 'fail' and r.get('stops', 0) < MAX_STOP]
    if not open_pages:
        sys.exit(0)
    for _, r in open_pages:
        r['stops'] = r.get('stops', 0) + 1
    save_state(data, state)
    names = ', '.join(f'`{r.get("path") or k}`' for k, r in open_pages)
    out({'decision': 'block', 'reason': f'House style lint: the last publish of {names} was denied, and no later publish passed. '
         'Fix the failures from the lint and publish again before you end the turn. '
         'If you cannot fix a rule, tell the user which rule and why.'})


def compact(data):
    try:
        state = load_state(data)
        state['compacted'] = True
        save_state(data, state)
    except Exception:  # the context text comes out also when the state cannot be saved
        pass
    sys.stdout.write(read(COMPACT))
    sys.exit(0)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    event = {'pre': 'PreToolUse', 'post': 'PostToolUse', 'stop': 'Stop'}.get(mode, 'PreToolUse')
    try:
        data = json.load(sys.stdin)
        {'pre': pre, 'post': post, 'stop': stop, 'compact': compact}[mode](data)
    except SystemExit:
        raise
    except Exception as e:  # never block because of an error in this script
        if mode == 'stop':
            sys.exit(0)
        if mode == 'compact':
            sys.stdout.write(read(COMPACT))
            sys.exit(0)
        context(event, f'House style check could not run ({type(e).__name__}: {e}). Examine the page against artifacts.md yourself.')


if __name__ == '__main__':
    main()
