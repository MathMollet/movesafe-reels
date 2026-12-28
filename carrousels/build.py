import sys, html, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
FONTS = ROOT / "fonts"

CSS = f"""
@font-face {{ font-family: Fraunces; font-weight: 600; src: url('file://{FONTS}/fraunces-latin-600-normal.woff2'); }}
@font-face {{ font-family: Fraunces; font-weight: 700; src: url('file://{FONTS}/fraunces-latin-700-normal.woff2'); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; }}
.s {{ width:1080px; height:1350px; position:relative; background:#F1F0EB; color:#13141A;
      font-family:Inter, sans-serif; padding:130px 120px; display:flex; flex-direction:column; justify-content:center; overflow:hidden; }}
.s.dark {{ background:#13141A; color:#F1F0EB; }}
.top {{ position:absolute; top:70px; left:120px; right:120px; display:flex; justify-content:space-between; align-items:center;
        font-size:30px; font-weight:600; color:#676B75; }}
.dark .top {{ color:#9A9DA6; }}
.num {{ background:#FFFFFF; border:2px solid #D8D5CC; border-radius:40px; padding:8px 22px; color:#454853; }}
.dark .num {{ background:#1F2029; border-color:#2E3040; color:#C9CAD0; }}
.brand {{ display:flex; align-items:center; gap:14px; }}
.dot {{ width:48px; height:48px; border-radius:11px; background:url('file://{ROOT}/logo-movesafe.png') center/cover; }}
.foot {{ position:absolute; bottom:70px; left:120px; right:120px; display:flex; justify-content:space-between;
         font-size:28px; color:#676B75; }}
.dark .foot {{ color:#9A9DA6; }}
.kicker {{ font-size:34px; font-weight:700; letter-spacing:2px; text-transform:uppercase; color:#BF3E22; margin-bottom:34px; }}
.dark .kicker {{ color:#FF8266; }}
h1 {{ font-family:Fraunces; font-weight:700; font-size:118px; line-height:1.02; letter-spacing:-2px; }}
h2 {{ font-family:Fraunces; font-weight:600; font-size:84px; line-height:1.06; letter-spacing:-1px; margin-bottom:44px; }}
p {{ font-size:44px; line-height:1.38; color:#454853; }}
.dark p {{ color:#C9CAD0; }}
p + p {{ margin-top:28px; }}
.sub {{ margin-top:48px; font-size:46px; }}
.acc {{ color:#BF3E22; }}
.dark .acc {{ color:#FF8266; }}
.bar {{ width:120px; height:12px; background:#FF6B47; border-radius:6px; margin-bottom:56px; }}
.big {{ font-family:Fraunces; font-weight:700; font-size:200px; line-height:1; color:#FF6B47; margin-bottom:30px; }}
.strike {{ font-family:Fraunces; font-weight:700; font-size:150px; line-height:1; position:relative; display:inline-block; margin:10px 0 50px; }}
.strike::after {{ content:''; position:absolute; left:-12px; right:-12px; top:52%; height:14px; background:#FF6B47; transform:rotate(-4deg); border-radius:7px; }}
.list {{ list-style:none; }}
.list li {{ display:flex; gap:28px; align-items:flex-start; font-size:42px; line-height:1.3; padding:26px 0; border-bottom:2px solid #D8D5CC; }}
.list li:last-child {{ border-bottom:none; }}
.chk {{ flex:0 0 52px; height:52px; border-radius:12px; background:#FF6B47; color:#fff; font-weight:700; font-size:32px;
        display:flex; align-items:center; justify-content:center; margin-top:-2px; }}
.card {{ background:#FFFFFF; border:2px solid #D8D5CC; border-radius:28px; padding:50px 56px; }}
.ask {{ margin-top:56px; display:inline-block; background:#FF6B47; color:#fff; font-weight:700; font-size:40px; padding:24px 40px; border-radius:18px; }}
"""

def page(slides, out_prefix):
    total = len(slides)
    parts = []
    for i, (cls, body) in enumerate(slides, 1):
        parts.append(f"""<section class="s {cls}" id="s{i}">
<div class="top"><span class="num">{i}/{total}</span><span class="brand"><span class="dot"></span>MoveSafe</span></div>
{body}
<div class="foot"><span>@movesafe_etat_des_lieux</span><span>movesafe-app.com</span></div>
</section>""")
    doc = f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(parts)}</body></html>"
    hp = ROOT / f"{out_prefix}.html"
    hp.write_text(doc, encoding="utf-8")
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width":1080, "height":1350})
        pg.goto(f"file://{hp}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        for i in range(1, total + 1):
            el = pg.locator(f"#s{i}")
            el.screenshot(path=str(ROOT / "out" / f"{out_prefix}-{i:02d}.png"))
            # overflow check
            ov = pg.evaluate(f"(()=>{{const s=document.getElementById('s{i}');return s.scrollHeight>s.clientHeight}})()")
            if ov: print("OVERFLOW", out_prefix, i)
        b.close()

C1 = [
 ("dark", """<div class="kicker">Entrée · sortie</div>
<h1>« Deux badges ou un seul ? »</h1>
<p class="sub">Les lignes de l'état des lieux qu'on remplit <span class="acc">trop vite</span>.</p>"""),
 ("", """<div class="bar"></div>
<h2>La dernière page, remplie debout dans l'entrée.</h2>
<p>Les murs, les sols, la cuisine : décrits avec soin.</p>
<p>Les compteurs et les clés, en trente secondes. C'est pourtant cette page qu'on relit à la sortie, quand il manque quelque chose.</p>"""),
 ("", """<div class="kicker">1 · Compteurs</div>
<h2>Un index sans photo, personne ne peut le vérifier.</h2>
<p>Notez le <span class="acc">numéro du compteur</span> avec l'index, et photographiez-le.</p>
<p>Électricité, gaz, eau.</p>"""),
 ("", """<div class="kicker">2 · Clés</div>
<h2>« 3 clés » ne dit pas lesquelles.</h2>
<p>Porte d'entrée, cave, local vélo : <span class="acc">une ligne chacune</span>.</p>"""),
 ("", """<div class="kicker">3 · Badges et télécommandes</div>
<h2>Comptés un par un.</h2>
<p>Avec, pour chacun, <span class="acc">ce qu'il ouvre</span> : portail, garage, local poubelles.</p>"""),
 ("", """<div class="kicker">4 · Boîte aux lettres</div>
<h2>La clé qu'on oublie.</h2>
<p>Souvent, elle n'est pas sur le même anneau que les autres. Elle mérite <span class="acc">sa propre ligne</span>.</p>"""),
 ("", """<div class="kicker">Le mot à bannir</div>
<div class="strike">trousseau</div>
<p>Un « trousseau » ne se compte pas. À la sortie, personne ne sait ce qu'il contenait.</p>"""),
 ("", """<h2>À relire avant de signer</h2>
<ul class="list">
<li><span class="chk">✓</span><span>Compteurs : numéro, index, photo</span></li>
<li><span class="chk">✓</span><span>Clés : une ligne par porte</span></li>
<li><span class="chk">✓</span><span>Badges et télécommandes : un par un, avec ce qu'ils ouvrent</span></li>
<li><span class="chk">✓</span><span>Clé de boîte aux lettres</span></li>
</ul>"""),
 ("dark", """<div class="bar"></div>
<h2>Dans MoveSafe, ces lignes font partie de l'état des lieux.</h2>
<p>Relevés de compteurs, clés, badges, télécommandes et boîte aux lettres : saisis dans l'EDL et <span class="acc">signés avec lui</span>.</p>
<div><span class="ask">Enregistrez pour votre prochaine entrée</span></div>"""),
]

C2 = [
 ("dark", """<div class="kicker">Sortie de location</div>
<h1>Le litige se désamorce <span class="acc">avant</span>.</h1>
<p class="sub">Le pré-état des lieux, en 4 réflexes.</p>"""),
 ("", """<div class="bar"></div>
<h2>Le jour de la sortie, il est trop tard.</h2>
<p>Trop tard pour reboucher les trous ou détartrer la robinetterie.</p>
<p>Le locataire découvre les retenues possibles en même temps que vous. La discussion commence mal.</p>"""),
 ("", """<div class="kicker">La visite conseil</div>
<h2>Quelques semaines avant le départ.</h2>
<p>Aucun texte ne l'impose, et elle <span class="acc">ne remplace pas</span> l'état des lieux de sortie.</p>
<p>Elle change surtout le ton de la sortie.</p>"""),
 ("", """<div class="big">1</div>
<h2>Venir avec l'EDL d'entrée.</h2>
<p>Pas avec ses souvenirs.</p>"""),
 ("", """<div class="big">2</div>
<h2>Parcourir chaque pièce avec le locataire.</h2>
<p>Ensemble, pas chacun de son côté.</p>"""),
 ("", """<div class="big">3</div>
<h2>Usure normale ou dégradation ?</h2>
<p>L'usure due au temps et à un usage normal <span class="acc">n'est pas à la charge du locataire</span>.</p>
<p style="font-size:32px;color:#676B75">Loi du 6 juillet 1989, art. 7 · décret n° 2016-382</p>"""),
 ("", """<div class="big">4</div>
<h2>Laisser une liste écrite.</h2>
<p>Ce qu'il peut encore réparer ou nettoyer avant de partir.</p>"""),
 ("", """<h2>Le jour J, on vérifie. On ne découvre plus rien.</h2>
<ul class="list">
<li><span class="chk">1</span><span>L'EDL d'entrée en main</span></li>
<li><span class="chk">2</span><span>Chaque pièce, avec le locataire</span></li>
<li><span class="chk">3</span><span>Usure normale ou dégradation</span></li>
<li><span class="chk">4</span><span>Une liste écrite</span></li>
</ul>"""),
 ("dark", """<div class="bar"></div>
<h2>Le jour de la sortie, dans MoveSafe</h2>
<p>Les photos de l'entrée sont horodatées et rattachées à chaque élément. Vous comparez la sortie à l'entrée, <span class="acc">élément par élément</span>.</p>
<div><span class="ask">Enregistrez pour votre prochaine sortie</span></div>"""),
]

if __name__ == "__main__":
    (ROOT / "out").mkdir(exist_ok=True)
    page(C1, "carrousel-compteurs-cles")
    page(C2, "carrousel-pre-etat-des-lieux")
    print("done")
