"""Print a text outline of an HTML artifact for review, without the CSS, the script and the code.

Run: python outline.py <page.html>
For each tab and each sub-tab of a tab group: the components in order, with headings, foldable
titles and short text, then the word count and the prose share. Code blocks, SVG and images show as one line each.
To review a change, run it on the page and on the reviewed copy, and diff the two outlines.

Prose: words in p, li, .note and .lead, outside code, tables and foldable titles.
Words: all visible words outside code blocks.
"""
import html.parser, re, sys

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
SKIP = {'style', 'script', 'svg', 'pre', 'head', 'title'}
SHOW = {'card', 'rec', 'note', 'tw', 'fl', 'cb', 'stats', 'bars', 'tiles', 'rm', 'inv', 'tree-box', 'box', 'marks'}
PROSE_TAGS = {'p', 'li'}
PROSE_CLASSES = {'note', 'lead'}
INLINE = {'b', 'i', 'em', 'strong', 'code', 'a', 'small', 'kbd', 'sup', 'sub', 'u', 's', 'abbr', 'mark'}


class Outline(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.lines, self.tabs, self.tab = [], [], [], None
        self.buf, self.skip = '', 0

    def depth(self):
        return sum(1 for _, c in self.stack if c & SHOW or 'body' in c)

    def flush(self):
        t = ' '.join(self.buf.split())
        if t and self.tab is not None:
            words = len(t.split())
            self.tab['words'] += words
            tags = {x for x, _ in self.stack if x not in INLINE and x != 'span'}
            cls = set().union(*(c for _, c in self.stack)) if self.stack else set()
            in_title = 'summary' in tags
            if not in_title and 'table' not in tags and (tags & PROSE_TAGS or cls & PROSE_CLASSES):
                self.tab['prose'] += words
            if in_title or tags & {'h1', 'h2', 'h3', 'th'} or 'lbl' in cls:
                self.add(t[:90])
            elif words > 0 and (tags & PROSE_TAGS or cls & PROSE_CLASSES):
                self.add(f'"{t[:70]}{"…" if len(t) > 70 else ""}" ({words} w)')
        self.buf = ''

    def add(self, text):
        self.lines.append('  ' * self.depth() + text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get('class') or '').split())
        if self.skip or tag in SKIP:
            if not self.skip:
                self.flush()
                if tag == 'pre' and self.tab is not None:
                    self.tab['code'] += 1
                self.add({'pre': '[code block]', 'svg': '[svg]'}.get(tag, '')) if tag in ('pre', 'svg') else None
            if tag not in VOID:
                self.skip += 1
            return
        if tag in INLINE or tag == 'span':
            if tag in ('span', 'small'):
                self.buf += ' '
            self.stack.append((tag, cls))
            return
        self.flush()
        if tag == 'section' and cls & {'tab', 'sub'}:
            self.tab = {'name': a.get('data-p', '?'), 'words': 0, 'prose': 0, 'code': 0, 'start': len(self.lines)}
            self.tabs.append(self.tab)
            self.lines.append(f'\n== {"TAB" if "tab" in cls else "SUB-TAB"} {self.tab["name"]}')
        if tag == 'img':
            self.add('[image]')
        if cls & SHOW:
            self.add(f'<{".".join(sorted(cls & SHOW))}>')
        if tag not in VOID:
            self.stack.append((tag, cls))

    def handle_endtag(self, tag):
        if self.skip:
            if tag not in VOID:
                self.skip -= 1
            return
        if tag not in INLINE and tag != 'span':
            self.flush()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, d):
        if not self.skip:
            self.buf += d


def main(path):
    sys.stdout.reconfigure(encoding='utf-8')  # the Windows console code page cannot print the marks
    page = open(path, encoding='utf-8').read()
    o = Outline()
    o.feed(page)
    o.flush()
    print('\n'.join(x for x in o.lines if x.strip()))
    print('\n== SUMMARY')
    print(f'{"Tab":<24}{"Words":>7}{"Prose":>7}{"Share":>7}{"Code":>6}')
    for t in o.tabs:
        share = f'{100 * t["prose"] // t["words"]}%' if t['words'] else '-'
        flag = '  over 1,500 words' if t['words'] > 1500 else ''
        flag += '  prose over 50%' if t['words'] and t['prose'] * 2 > t['words'] else ''
        print(f'{t["name"]:<24}{t["words"]:>7}{t["prose"]:>7}{share:>7}{t["code"]:>6}{flag}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1])
