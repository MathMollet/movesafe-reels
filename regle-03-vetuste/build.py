"""Gabarit B des Reels MoveSafe : « le bureau » vu de dessus (HyperFrames).
Un seul décor continu. La caméra (tableau K) va d'objet en objet, le crayon la guide.
Nuit sous la lampe = le risque. Soleil = la solution MoveSafe. Fin identique au gabarit A."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
OFF, TOTAL = 0.2, 25.4
WORDS = json.load(open(HERE / "vo_words.json"))
# (premier mot, dernier mot, mots surlignés, d = nuit / l = jour)
PHRASES = [(2, 10, {10}, "d"), (11, 20, {18, 19, 20}, "d"), (21, 28, {27, 28}, "d"), (30, 32, {32}, "d"),
           (33, 39, {36}, "d"), (41, 46, {42, 43, 44}, "d"), (47, 54, {53, 54}, "d"), (55, 59, {58, 59}, "d"),
           (60, 70, {68, 69, 70}, "l"), (71, 77, {77}, "l")]

def captions():
    out, js = [], []
    for ci, (a, b, hls, tone) in enumerate(PHRASES):
        t0 = WORDS[a][1] + OFF - .06
        t1 = WORDS[PHRASES[ci + 1][0]][1] + OFF - .08 if ci + 1 < len(PHRASES) else TOTAL
        groups, i = [], a
        while i <= b:
            j = i
            if i in hls:
                while j + 1 <= b and j + 1 in hls: j += 1
            groups.append((" ".join(w[0] for w in WORDS[i:j + 1]), i in hls, WORDS[i][1])); i = j + 1
        sp = []
        for gi, (txt, hl, ws) in enumerate(groups):
            w = f"cap{ci}w{gi}"; t = max(t0, ws + OFF - .04)
            sp.append(f'<span class="cw hl" id="{w}"><span class="hlbg" id="{w}b"></span><span class="hlt">{txt}</span></span>' if hl else f'<span class="cw" id="{w}">{txt}</span>')
            js.append(f'tl.fromTo("#{w}",{{opacity:0,y:14,filter:"blur(5px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.14,ease:"power3.out"}},{t:.2f});')
            if hl: js.append(f'tl.fromTo("#{w}b",{{scaleX:0}},{{scaleX:1,duration:.22,ease:"expo.out"}},{t + .03:.2f});')
        out.append(f'<div class="cap {tone} clip" id="cap{ci}" data-start="{t0:.2f}" data-duration="{t1 - t0:.2f}" data-track-index="{10 + ci % 2}">{" ".join(sp)}</div>')
        if ci + 1 < len(PHRASES):
            js.append(f'tl.to("#cap{ci}",{{opacity:0,y:-18,filter:"blur(6px)",duration:.14,ease:"power3.in"}},{t1 - .15:.2f});')
    return "\n".join(out), "\n".join(js)

CHIPS = "".join(
    f'<div class="yr" id="yr{i}" style="left:{(1250 - 330) if i % 2 == 0 else (1250 + 70)}px;top:{560 + i * 240}px">'
    f'<div class="yrp"></div><div class="yrp old" style="opacity:{i / 5:.2f}"></div><span>An {i + 1}</span></div>' for i in range(6))
KEYS = "".join(f'<i class="{"kc" if k == "=" else ""}" id="key{n}">{k}</i>' for n, k in enumerate("7 8 9 ÷ 4 5 6 × 1 2 3 − 0 , % =".split()))
RECEIPT = ('<div class="rl rh" id="rl0"><span>Neuf</span><b>1 000 €</b></div>' +
           "".join(f'<div class="rl" id="rl{i}"><span>An {i}</span><b>−100 €</b></div>' for i in range(1, 7)) +
           '<div class="rt" id="rt"><span>Reste</span><b>400 €</b></div>')
LOGO = '<img src="assets/logo-movesafe.png" alt="MoveSafe" style="display:block;width:100%;height:100%;border-radius:23%"/>'
CURSOR = '<svg viewBox="0 0 40 52" width="56" height="72"><path d="M4 3 L4 42 L14 32 L21 48 L28 45 L21 29 L35 29 Z" fill="#13141A" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>'

html = (HERE / "gabarit.tpl").read_text(encoding="utf-8")
cap, capjs = captions()
for k, v in dict(CAP_HTML=cap, CAP_JS=capjs, CHIPS=CHIPS, KEYS=KEYS, RECEIPT=RECEIPT, LOGO=LOGO, CURSOR=CURSOR, TOTAL=TOTAL, OFF=OFF).items():
    html = html.replace("@@" + k + "@@", str(v))
(HERE / "index.html").write_text(html, encoding="utf-8")
print("ok")
