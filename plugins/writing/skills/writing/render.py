"""Render an HTML artifact for review: screenshots and a side-scroll check.

Run: python render.py <page.html> <out folder>
Writes desktop-light.png, desktop-dark.png, phone-light.png and phone-dark.png, then prints a JSON
summary: the screenshot paths and, for each size, the elements that are wider than the screen.
Needs Playwright with Chromium (pip install playwright; python -m playwright install chromium).
Exit code 2: Playwright is not installed.
"""
import json, os, pathlib, sys

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print(json.dumps({'error': 'Playwright is not installed. Do a source review only.'}))
    sys.exit(2)

SIZES = {'desktop': (1280, 900), 'phone': (390, 844)}
WIDE = """() => { const w = document.documentElement.clientWidth, out = [];
  for (const e of document.querySelectorAll('body *')) { const r = e.getBoundingClientRect();
    if (r.width && r.right > w + 1 && !e.closest('.scroll,.tscroll,.box,nav.tabs'))
      out.push(e.tagName.toLowerCase() + (e.className ? '.' + String(e.className).split(' ').join('.') : '') + ' ' + (e.textContent || '').trim().slice(0, 40)); }
  return { sideScroll: document.documentElement.scrollWidth > w, wide: out.slice(0, 10) }; }"""


def main(page, folder):
    os.makedirs(folder, exist_ok=True)
    url = pathlib.Path(page).resolve().as_uri()
    result = {'shots': [], 'checks': {}}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, (w, h) in SIZES.items():
            for scheme in ('light', 'dark'):
                ctx = browser.new_context(viewport={'width': w, 'height': h}, color_scheme=scheme)
                tab = ctx.new_page()
                tab.goto(url, wait_until='networkidle')
                shot = os.path.join(folder, f'{name}-{scheme}.png')
                tab.screenshot(path=shot, full_page=True)
                result['shots'].append(shot)
                if scheme == 'light':
                    result['checks'][name] = tab.evaluate(WIDE)
                ctx.close()
        browser.close()
    print(json.dumps(result, indent=1))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
