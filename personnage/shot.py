import sys,glob
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    try: b=p.chromium.launch()
    except Exception:
        c=[x for x in glob.glob('/root/.cache/**/chrome-headless-shell',recursive=True)+glob.glob('/opt/**/chrome-headless-shell',recursive=True)+glob.glob('/opt/**/chrome',recursive=True)][0]
        b=p.chromium.launch(executable_path=c)
    g=b.new_page(viewport={'width':2160,'height':1300}); g.goto('file:///home/claude/movesafe-reels/personnage/planche.html'); g.wait_for_timeout(500); g.screenshot(path='planche.png'); b.close()
