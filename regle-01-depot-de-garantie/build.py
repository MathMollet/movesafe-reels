"""Standard Reels MoveSafe — génère index.html (HyperFrames).
Grammaire du film de lancement : pièce en perspective nuit → jour, lampe, traits corail,
profondeur de champ, interfaces 3D, sous-titres karaoké, puces mono."""
import pathlib, math

OUT = pathlib.Path(__file__).with_name("index.html")
VP = (540, 840)
TL, TR, BR, BL = (250, 470), (830, 470), (830, 1190), (250, 1190)
K = 6.0


def ray(p, s):
    return (VP[0] + (p[0] - VP[0]) * s, VP[1] + (p[1] - VP[1]) * s)


def pts(*ps):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)


NIGHT = dict(ceil="#17181E", back="#262832", left="#1C1D24", right="#202229", floor="#131419",
             grid="#1D1F26", door="#2C2E39", frame="#393C48", handle="#8E919B", win="#17213A",
             winframe="#2E3140", base="#30323D")
DAY = dict(ceil="#F5F2ED", back="#EEE9E1", left="#E4DDD2", right="#E8E1D6", floor="#E7D8C0",
           grid="#D8C7AA", door="#FAF8F4", frame="#DDD5C8", handle="#9C958A", win="#DDEBF6",
           winframe="#F7F4EF", base="#E0D8CB")


def room(p, rid, night=True):
    o = []
    o.append(f'<svg class="roomsvg" viewBox="0 0 1080 1920" width="1080" height="1920" overflow="visible">')
    o.append(f'<defs><radialGradient id="{rid}glow" cx="540" cy="600" r="900" gradientUnits="userSpaceOnUse">'
             + ('<stop offset="0" stop-color="#FFB27A" stop-opacity=".30"/><stop offset=".45" stop-color="#FF8A55" stop-opacity=".07"/><stop offset="1" stop-color="#000" stop-opacity="0"/>'
                if night else
                '<stop offset="0" stop-color="#FFFFFF" stop-opacity=".55"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>')
             + '</radialGradient>'
             + f'<linearGradient id="{rid}win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["win"]}"/><stop offset="1" stop-color="{"#22305A" if night else "#F4F8FB"}"/></linearGradient></defs>')
    o.append(f'<rect x="-3000" y="-3000" width="7080" height="7920" fill="{p["floor"]}"/>')
    o.append(f'<polygon points="{pts(TL, TR, ray(TR, K), ray(TL, K))}" fill="{p["ceil"]}"/>')
    o.append(f'<polygon points="{pts(TL, BL, ray(BL, K), ray(TL, K))}" fill="{p["left"]}"/>')
    o.append(f'<polygon points="{pts(TR, BR, ray(BR, K), ray(TR, K))}" fill="{p["right"]}"/>')
    o.append(f'<polygon points="{pts(BL, BR, ray(BR, K), ray(BL, K))}" fill="{p["floor"]}"/>')
    # carrelage
    for i in range(0, 13):
        x = 250 + i * (580 / 12)
        a = (x, 1190); b = ray(a, K)
        o.append(f'<line x1="{a[0]:.1f}" y1="1190" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{p["grid"]}" stroke-width="3"/>')
    for s in [1.08, 1.18, 1.31, 1.48, 1.7, 2.0, 2.42, 3.0, 3.9, 5.2]:
        a = ray(BL, s); b = ray(BR, s)
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{p["grid"]}" stroke-width="3"/>')
    o.append(f'<rect x="250" y="470" width="580" height="720" fill="{p["back"]}"/>')
    o.append(f'<rect x="250" y="1166" width="580" height="24" fill="{p["base"]}"/>')
    # plinthes latérales
    o.append(f'<polygon points="{pts(BL, (250,1166), ray((250,1166),K), ray(BL,K))}" fill="{p["base"]}"/>')
    o.append(f'<polygon points="{pts(BR, (830,1166), ray((830,1166),K), ray(BR,K))}" fill="{p["base"]}"/>')
    # porte
    o.append(f'<rect x="590" y="786" width="190" height="404" fill="{p["frame"]}"/>')
    o.append(f'<g id="{rid}doorg"><rect id="{rid}door" x="602" y="798" width="166" height="392" fill="{p["door"]}"/>'
             f'<circle cx="748" cy="1004" r="8" fill="{p["handle"]}"/></g>')
    # fenêtre sur le mur droit
    def wp(s, v):
        return ray((830, 470 + 720 * v), s)
    o.append(f'<polygon points="{pts(wp(1.25,.22), wp(1.85,.22), wp(1.85,.62), wp(1.25,.62))}" fill="{p["winframe"]}"/>')
    o.append(f'<polygon points="{pts(wp(1.29,.25), wp(1.81,.25), wp(1.81,.59), wp(1.29,.59))}" fill="url(#{rid}win)"/>')
    o.append(f'<line x1="{wp(1.55,.25)[0]:.1f}" y1="{wp(1.55,.25)[1]:.1f}" x2="{wp(1.55,.59)[0]:.1f}" y2="{wp(1.55,.59)[1]:.1f}" stroke="{p["winframe"]}" stroke-width="8"/>')
    # radiateur mur gauche
    def lp(s, v):
        return ray((250, 470 + 720 * v), s)
    for j in range(7):
        s0 = 1.2 + j * 0.07
        o.append(f'<polygon points="{pts(lp(s0,.76), lp(s0+.05,.76), lp(s0+.05,.93), lp(s0,.93))}" fill="{p["frame"]}"/>')
    # lampe
    o.append(f'<g id="{rid}lamp"><line x1="540" y1="-400" x2="540" y2="560" stroke="{"#3A3C46" if night else "#BDB5A8"}" stroke-width="4"/>'
             f'<path d="M478 600 Q540 520 602 600 Z" fill="{"#30323C" if night else "#2B2C33"}"/>'
             f'<circle cx="540" cy="606" r="15" fill="{"#FFE6C8" if night else "#F4EFE6"}"/></g>')
    o.append(f'<rect x="-3000" y="-3000" width="7080" height="7920" fill="url(#{rid}glow)"/>')
    o.append('</svg>')
    return "".join(o)


LASER = (f'M250,1190 L830,1190 L830,470 L250,470 Z '
         f'M250,1190 L{ray(BL,3)[0]:.0f},{ray(BL,3)[1]:.0f} M830,1190 L{ray(BR,3)[0]:.0f},{ray(BR,3)[1]:.0f} '
         f'M250,470 L{ray(TL,3)[0]:.0f},{ray(TL,3)[1]:.0f} M830,470 L{ray(TR,3)[0]:.0f},{ray(TR,3)[1]:.0f}')

# ---------------- sous-titres karaoké ----------------
import json, re
OFF = 0.2
WORDS = json.load(open(pathlib.Path(__file__).with_name("vo_words.json")))
PHRASES = [(6, 11, {9, 10, 11}, "d"), (12, 20, {18, 19, 20}, "d"), (21, 34, {33, 34}, "d"), (35, 42, {41, 42}, "d"),
           (43, 53, {47, 48, 49}, "d"), (54, 58, {58}, "d"), (59, 66, {61, 62, 63}, "l"), (67, 73, {73}, "l")]
TOTAL = 23.5


def caption_html():
    out, js = [], []
    for ci, (a, b, hls, tone) in enumerate(PHRASES):
        t0 = WORDS[a][1] + OFF - 0.06
        t1 = (WORDS[PHRASES[ci + 1][0]][1] + OFF - 0.08) if ci + 1 < len(PHRASES) else TOTAL
        groups, i = [], a
        while i <= b:
            if i in hls:
                j = i
                while j + 1 <= b and j + 1 in hls: j += 1
                groups.append((" ".join(w[0] for w in WORDS[i:j + 1]), True, WORDS[i][1])); i = j + 1
            else:
                groups.append((WORDS[i][0], False, WORDS[i][1])); i += 1
        spans = []
        for gi, (txt, hl, ws) in enumerate(groups):
            wid = f"cap{ci}w{gi}"
            if hl:
                spans.append(f'<span class="cw hl" id="{wid}"><span class="hlbg" id="{wid}b"></span><span class="hlt">{txt}</span></span>')
            else:
                spans.append(f'<span class="cw" id="{wid}">{txt}</span>')
            t = max(t0, ws + OFF - 0.04)
            js.append(f'tl.fromTo("#{wid}",{{opacity:0,y:14,filter:"blur(5px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.14,ease:"power3.out"}},{t:.2f});')
            if hl:
                js.append(f'tl.fromTo("#{wid}b",{{scaleX:0}},{{scaleX:1,duration:.22,ease:"expo.out"}},{t + 0.03:.2f});')
        out.append(f'<div class="cap {tone} clip" id="cap{ci}" data-start="{t0:.2f}" data-duration="{t1 - t0:.2f}" data-track-index="{10 + ci % 2}">{" ".join(spans)}</div>')
        if ci + 1 < len(PHRASES):
            js.append(f'tl.to("#cap{ci}",{{opacity:0,y:-18,filter:"blur(6px)",duration:.14,ease:"power3.in"}},{t1 - 0.15:.2f});')
    return "\n".join(out), "\n".join(js)


# ancienne horloge -> horloge calée sur la voix
ANCH = [(0, 0), (2.75, 3.3), (3.65, 4.15), (4.3, 5.1), (6.45, 5.85), (7.05, 6.4), (7.65, 6.75), (9.0, 9.05), (9.95, 10.15),
        (10.25, 11.1), (11.55, 11.45), (12.15, 11.95), (12.5, 13.0), (13.8, 14.35), (15.3, 15.55), (16.0, 15.85),
        (16.45, 16.25), (18.2, 17.25), (20.0, 18.85), (20.6, 19.4), (21.45, 20.2), (22.85, 21.1), (25.0, 23.5)]


def M(t):
    for (a0, b0), (a1, b1) in zip(ANCH, ANCH[1:]):
        if a0 <= t <= a1:
            return b0 + (t - a0) * (b1 - b0) / (a1 - a0)
    return t


CAP_HTML, CAP_JS = caption_html()

# ---------------- objets ----------------
KEYS = '''<svg viewBox="0 0 300 260" width="300" height="260" overflow="visible">
<defs><linearGradient id="km" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F4F6"/><stop offset=".5" stop-color="#C5C8CF"/><stop offset="1" stop-color="#8C9099"/></linearGradient>
<linearGradient id="kt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF8A66"/><stop offset="1" stop-color="#D9482A"/></linearGradient></defs>
<circle id="kring" cx="96" cy="70" r="44" fill="none" stroke="url(#km)" stroke-width="11"/>
<g transform="rotate(28 96 70)"><circle cx="96" cy="160" r="30" fill="url(#km)"/><circle cx="96" cy="160" r="11" fill="#13141A"/>
<rect x="88" y="186" width="16" height="96" rx="4" fill="url(#km)"/><path d="M104 236 h20 v10 h-10 v8 h12 v10 h-22z" fill="url(#km)"/></g>
<g transform="rotate(-24 96 70)"><rect x="66" y="112" width="62" height="54" rx="14" fill="url(#km)"/><rect x="88" y="160" width="18" height="96" rx="4" fill="url(#km)"/><path d="M106 214 h18 v12 h-18z M106 236 h24 v12 h-24z" fill="url(#km)"/></g>
<g transform="rotate(-62 96 70)"><path d="M96 112 l26 10 v82 a26 26 0 0 1 -52 0 v-82z" fill="url(#kt)"/><circle cx="96" cy="128" r="7" fill="#13141A" opacity=".5"/></g>
</svg>'''

ICON = '''<svg viewBox="0 0 100 100" width="100%" height="100%"><defs><linearGradient id="ig{n}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FF4A22"/></linearGradient></defs>
<rect width="100" height="100" rx="23" fill="url(#ig{n})"/>
<path d="M27 53 L50 32 L73 53" fill="none" stroke="#fff" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M33 49 V72 H50" fill="none" stroke="#fff" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M53 64 L60 71 L74 56" fill="none" stroke="#fff" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'''

TICKS = "".join(
    f'<rect class="tk" id="tk{i}" x="-5" y="-252" width="10" height="{38 if i % 5 == 0 else 26}" rx="5" '
    f'transform="rotate({i * 6})" fill="#3A3C47"/>' for i in range(60))

CURSOR = '''<svg viewBox="0 0 40 52" width="56" height="72"><path d="M4 3 L4 42 L14 32 L21 48 L28 45 L21 29 L35 29 Z" fill="#13141A" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>'''

J0, J1, J2, J3, J4, TOT = f"{M(0.15):.2f}", f"{M(2.55):.2f}", f"{M(3.75):.2f}", f"{M(13.8):.2f}", f"{M(15.9):.2f}", TOTAL
HTML = f'''<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family:"Inter Display"; font-weight:900; src:url("assets/fonts/InterDisplay-Black.otf"); }}
:root {{ --coral:#FF6B47; --coral-d:#BF3E22; --ink:#13141A; --cream:#F1F0EB; --green:#2E9E62; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1920px; overflow:hidden; background:#0E0F13; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:Inter, sans-serif; }}
.layer {{ position:absolute; inset:0; overflow:hidden; }}
.abs {{ position:absolute; }}
.cam {{ position:absolute; inset:0; }}
.roomsvg {{ position:absolute; left:0; top:0; }}
.mono {{ font-family:"DejaVu Sans Mono", monospace; }}
.disp {{ font-family:"Inter Display", Inter, sans-serif; }}
/* grain + vignette */
#grain {{ position:absolute; inset:0; z-index:50; opacity:.06; mix-blend-mode:overlay; pointer-events:none; }}
.vig {{ position:absolute; inset:0; background:radial-gradient(ellipse 75% 60% at 50% 42%, rgba(0,0,0,0) 40%, rgba(0,0,0,.62) 100%); }}
.vigl {{ position:absolute; inset:0; background:radial-gradient(ellipse 80% 65% at 50% 40%, rgba(255,255,255,0) 50%, rgba(120,100,80,.16) 100%); }}
/* sous-titres */
.cap {{ position:absolute; left:110px; width:860px; top:1150px; text-align:center; font-weight:600; font-size:48px; line-height:1.32; letter-spacing:-.01em; z-index:40; }}
.cap.d {{ color:#fff; text-shadow:0 2px 18px rgba(0,0,0,.45); }}
.cap.l {{ color:var(--ink); }}
.cw {{ display:inline-block; position:relative; }}
.hl {{ padding:0 10px; margin:0 -2px; }}
.hlbg {{ position:absolute; left:0; right:0; top:4px; bottom:2px; background:var(--coral); transform-origin:0 50%; border-radius:4px; }}
.hlt {{ position:relative; color:#fff; text-shadow:none; }}
/* puces */
.chip {{ position:absolute; top:300px; height:64px; padding:0 26px; border-radius:32px; display:flex; align-items:center; gap:14px;
  background:rgba(32,33,41,.78); border:1.5px solid rgba(255,255,255,.08); color:#E9E9EE; font-size:30px; z-index:30; }}
.chip .dot {{ width:16px; height:16px; border-radius:50%; background:var(--coral); box-shadow:0 0 14px var(--coral); }}
#chipL {{ left:110px; }} #chipR {{ right:110px; }}
#jnum {{ font-weight:700; color:#fff; }}
#jtot {{ color:#8D909B; font-size:24px; }}
/* S1 */
#hk1 {{ left:110px; top:430px; color:#fff; font-weight:600; font-size:56px; z-index:20; }}
#hk2 {{ left:96px; top:505px; font-weight:900; font-size:196px; line-height:1; color:#fff; padding:6px 30px 18px; z-index:20; letter-spacing:-.03em; }}
#hk2bg {{ position:absolute; inset:0; background:var(--coral); border-radius:10px; transform-origin:0 50%; box-shadow:0 20px 60px rgba(255,107,71,.35); }}
#hk2t {{ position:relative; }}
#laser {{ position:absolute; left:0; top:0; }}
#doorlight {{ left:602px; top:798px; width:166px; height:392px; background:linear-gradient(180deg,#E9B48E,#B9653F); opacity:.75; }}
/* S2 */
#keys {{ left:0; top:0; width:300px; height:260px; }}
#impact {{ left:400px; top:1452px; width:300px; height:70px; border-radius:50%; border:5px solid var(--coral); }}
#ktag {{ left:470px; top:1080px; background:#fff; border-radius:22px; padding:22px 28px; box-shadow:0 24px 60px rgba(0,0,0,.35); }}
#ktag .t1 {{ font-weight:700; font-size:36px; color:var(--ink); }}
#ktag .t2 {{ font-size:28px; color:var(--coral-d); margin-top:8px; }}
#kline {{ left:0; top:0; }}
/* S3 */
#s3persp {{ position:absolute; inset:0; perspective:1600px; }}
#card {{ left:140px; top:470px; width:800px; background:#fff; border-radius:30px; padding:34px 38px 18px; box-shadow:0 40px 90px rgba(0,0,0,.45); }}
#card .hd {{ display:flex; justify-content:space-between; align-items:baseline; margin-bottom:14px; }}
#card .hd b {{ font-size:28px; letter-spacing:.08em; color:#454853; font-weight:800; }}
#card .hd span {{ font-size:24px; color:#8D909B; }}
.row {{ position:relative; display:flex; justify-content:space-between; align-items:center; height:104px; border-top:2px solid #EEEBE4; font-size:40px; font-weight:600; color:var(--ink); padding:0 6px; }}
.row .v {{ font-size:35px; color:#454853; }}
.row .cur {{ display:inline-block; width:4px; height:36px; background:var(--coral); margin-left:4px; vertical-align:middle; }}
#r2hl {{ position:absolute; inset:6px -14px; border:4px solid var(--coral); border-radius:16px; background:rgba(255,107,71,.07); }}
.vchip {{ position:absolute; left:150px; height:96px; padding:0 34px 0 24px; border-radius:24px; display:flex; align-items:center; gap:20px; font-size:40px; font-weight:700; box-shadow:0 24px 60px rgba(0,0,0,.35); }}
.vchip .ic {{ width:56px; height:56px; border-radius:16px; display:flex; align-items:center; justify-content:center; color:#fff; font-size:36px; font-weight:900; }}
.vchip .m {{ font-family:"Inter Display", Inter, sans-serif; font-weight:900; font-size:50px; }}
#vc1 {{ top:925px; background:#fff; color:var(--ink); }} #vc1 .ic {{ background:var(--green); }} #vc1 .m {{ color:var(--green); }}
#vc2 {{ top:1030px; left:300px; background:var(--coral); color:#fff; }} #vc2 .ic {{ background:#fff; color:var(--coral); }}
/* S4 */
#dial {{ left:290px; top:450px; width:500px; height:500px; }}
#dialface {{ position:absolute; inset:0; border-radius:50%; background:radial-gradient(circle at 50% 40%, #24262F, #17181E 70%); box-shadow:0 40px 100px rgba(0,0,0,.6), inset 0 0 0 2px rgba(255,255,255,.05); }}
#ticks {{ position:absolute; left:0; top:0; }}
#dcenter {{ position:absolute; left:0; right:0; top:150px; text-align:center; }}
.dv {{ position:absolute; left:0; right:0; font-family:"Inter Display", Inter, sans-serif; font-weight:900; font-size:132px; color:#fff; letter-spacing:-.03em; }}
.dl {{ position:absolute; left:0; right:0; top:150px; font-size:28px; color:#A6A9B3; }}
#dot {{ left:530px; top:690px; width:20px; height:20px; border-radius:50%; background:var(--coral); }}
#loyer {{ left:110px; top:390px; font-size:30px; color:#E9E9EE; }}
#horizon {{ left:-100px; width:1280px; height:6px; background:var(--coral); box-shadow:0 0 40px 10px rgba(255,140,90,.7); z-index:35; }}
#sunband {{ left:0; top:1920px; width:1080px; height:520px; background:linear-gradient(180deg, rgba(255,107,71,0) 0%, rgba(255,150,100,.55) 80%, rgba(255,200,160,.9) 100%); z-index:34; }}
/* S5 */
#s5persp {{ position:absolute; inset:0; perspective:1800px; }}
#phone {{ left:390px; top:290px; width:410px; height:830px; border-radius:64px; background:#16171C; padding:14px; box-shadow:0 60px 120px rgba(70,50,30,.35), inset 0 0 0 2px #2A2B33; }}
#scr {{ position:absolute; left:14px; top:14px; right:14px; bottom:14px; border-radius:52px; background:#F6F4F0; overflow:hidden; }}
#notch {{ position:absolute; left:50%; top:12px; width:110px; height:30px; margin-left:-55px; border-radius:15px; background:#16171C; }}
#apph {{ position:absolute; left:24px; top:70px; display:flex; align-items:center; gap:14px; font-weight:800; font-size:34px; color:var(--ink); }}
#appic {{ width:58px; height:58px; position:relative; }}
.ec {{ position:absolute; left:18px; right:18px; background:#fff; border-radius:22px; padding:18px 20px; box-shadow:0 8px 20px rgba(19,20,26,.06); }}
.ec .a {{ font-size:20px; color:#8D909B; font-weight:600; }} .ec .b {{ font-size:26px; font-weight:700; color:var(--ink); margin-top:4px; }} .ec .c {{ font-size:26px; font-weight:700; color:var(--coral-d); margin-top:2px; }}
#ec1 {{ top:160px; }} #ec2 {{ top:300px; }} #ec3 {{ top:440px; }}
#ec1ring {{ position:absolute; inset:-4px; border:4px solid var(--coral); border-radius:26px; }}
#pop {{ left:110px; top:560px; width:520px; background:#fff; border-radius:30px; padding:28px 30px; box-shadow:0 40px 90px rgba(70,50,30,.30); }}
#pop .a {{ font-size:26px; color:#8D909B; font-weight:600; }}
#pop .b {{ font-size:40px; font-weight:800; color:var(--ink); margin-top:6px; }}
#pop .c {{ font-family:"Inter Display", Inter, sans-serif; font-size:58px; font-weight:900; color:var(--coral-d); margin-top:2px; letter-spacing:-.02em; }}
#pop .d {{ display:inline-block; margin-top:14px; font-size:24px; color:var(--coral-d); background:#FFEDE7; border-radius:10px; padding:8px 14px; }}
#popchk {{ position:absolute; right:24px; top:24px; width:60px; height:60px; border-radius:18px; background:var(--green); display:flex; align-items:center; justify-content:center; color:#fff; font-size:38px; font-weight:900; }}
#iczoom {{ left:24px; top:70px; width:58px; height:58px; border-radius:14px; background:linear-gradient(135deg,#FF8A2A,#FF4A22); }}
/* S6 */
#s6bg {{ position:absolute; inset:0; background:rgba(246,244,240,.82); }}
#tile {{ left:0; top:0; width:1080px; height:1920px; background:linear-gradient(135deg,#FF8A2A,#FF4A22); z-index:5; }}
#logo {{ left:168px; top:470px; display:flex; align-items:center; gap:30px; }}
#logoic {{ width:150px; height:150px; position:relative; filter:drop-shadow(0 16px 30px rgba(255,90,40,.35)); }}
#wm {{ font-weight:800; font-size:124px; color:var(--ink); letter-spacing:-.035em; }}
#btn {{ left:240px; top:720px; width:600px; height:120px; border-radius:30px; background:var(--coral); color:#fff; font-weight:700; font-size:46px; display:flex; align-items:center; justify-content:center;
  box-shadow:0 24px 50px rgba(255,107,71,.35), 0 0 0 10px rgba(255,107,71,.12); }}
#btnt2 {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; }}
#url {{ left:0; width:1080px; top:880px; text-align:center; font-size:30px; color:#676B75; }}
#src {{ left:0; width:1080px; top:1020px; text-align:center; font-size:28px; color:#8D909B; }}
#cursor {{ left:0; top:0; z-index:12; }}
#ripple {{ left:780px; top:800px; width:40px; height:40px; border-radius:50%; border:4px solid #fff; }}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="25" data-width="1080" data-height="1920" data-motion-blur="on">

<!-- ===== NUIT : pièce (S1–S2) ===== -->
<div id="night" class="layer clip" data-start="0" data-duration="7.6" data-track-index="0" style="z-index:1">
 <div class="cam" id="ncam">
  {room(NIGHT, "n", True)}
  <div class="abs" id="doorlight"></div>
  <svg id="laser" class="abs" viewBox="0 0 1080 1920" width="1080" height="1920" overflow="visible"><path id="laserp" d="{LASER}" fill="none" stroke="#FF6B47" stroke-width="5" stroke-linecap="round" style="filter:drop-shadow(0 0 10px #FF6B47)"/></svg>
  <div class="abs" id="impact"></div>
  <svg id="kline" class="abs" viewBox="0 0 1080 1920" width="1080" height="1920"><path id="klinep" d="M600 1206 C 600 1260 560 1290 515 1300" fill="none" stroke="#FF6B47" stroke-width="4" stroke-dasharray="10 12"/></svg>
  <div class="abs" id="keys">{KEYS}</div>
  <div class="abs" id="ktag"><div class="t1">Remise des clés</div><div class="t2 mono">03/03 · J+0</div></div>
 </div>
 <div class="vig"></div>
 <div class="abs" id="hk1">Propriétaire :</div>
 <div class="abs disp" id="hk2"><div id="hk2bg"></div><span id="hk2t">2 mois.</span></div>
</div>

<!-- ===== S3 : la fiche de sortie ===== -->
<div id="s3" class="layer clip" data-start="7.05" data-duration="5.25" data-track-index="1" style="z-index:2">
 <div class="cam" id="s3room" style="filter:blur(14px) brightness(.6)">{room(NIGHT, "m", True)}</div>
 <div class="vig"></div>
 <div class="abs" id="s3white" style="inset:0;background:#fff;z-index:3"></div>
 <div id="s3persp"><div class="cam" id="s3cam">
  <div class="abs" id="card">
   <div class="hd"><b>ÉTAT DES LIEUX DE SORTIE</b><span class="mono">vs entrée</span></div>
   <div class="row"><span>Mur séjour</span><span class="v mono" id="v1"></span></div>
   <div class="row" id="row2"><div id="r2hl"></div><span style="position:relative">Plan de travail</span><span class="v mono" id="v2" style="position:relative;color:#BF3E22"></span></div>
   <div class="row"><span>Fenêtre</span><span class="v mono" id="v3"></span></div>
  </div>
  <div class="vchip" id="vc1"><div class="ic">=</div>Identique <span class="m">1 mois</span></div>
  <div class="vchip" id="vc2"><div class="ic">≠</div>Différences <span class="m">2 mois</span></div>
 </div></div>
 <div class="abs" id="dot" style="opacity:0"></div>
</div>

<!-- ===== S4 : le cadran ===== -->
<div id="s4" class="layer clip" data-start="12.15" data-duration="4.7" data-track-index="2" style="z-index:3">
 <div class="cam" id="s4room" style="filter:blur(18px) brightness(.45)">{room(NIGHT, "q", True)}</div>
 <div class="vig"></div>
 <div class="cam" id="s4cam">
  <div class="abs mono" id="loyer">Loyer 800 € hors charges</div>
  <div class="abs" id="dial">
   <div id="dialface"></div>
   <svg id="ticks" viewBox="-250 -250 500 500" width="500" height="500"><g id="tickg">{TICKS}</g></svg>
   <div id="dcenter">
    <div class="dv" id="dv0">+10 %</div><div class="dv" id="dv1">+80 €</div><div class="dv" id="dv2">+160 €</div><div class="dv" id="dv3">+240 €</div>
    <div class="dl mono" id="dl0">par mois de retard</div><div class="dl mono" id="dl1">1 mois de retard</div><div class="dl mono" id="dl2">2 mois de retard</div><div class="dl mono" id="dl3">3 mois de retard</div>
   </div>
  </div>
 </div>
</div>

<!-- ===== JOUR : S5 ===== -->
<div id="day" class="layer clip" data-start="16.05" data-duration="5.0" data-track-index="3" style="z-index:4">
 <div class="cam" id="dcam">{room(DAY, "j", False)}</div>
 <div class="vigl"></div>
 <div id="s5persp"><div class="cam" id="s5cam">
  <div class="abs" id="phone"><div id="scr">
   <div id="notch"></div>
   <div id="apph"><div id="appic">{ICON.format(n=1)}</div>Échéances</div>
   <div class="ec" id="ec1"><div id="ec1ring"></div><div class="a">Appartement T2 · Paul</div><div class="b">Restitution du dépôt</div><div class="c">avant le 3 mai</div></div>
   <div class="ec" id="ec2"><div class="a">Studio · Léa</div><div class="b">Restitution du dépôt</div><div class="c" style="color:#454853">avant le 12 avril</div></div>
   <div class="ec" id="ec3"><div class="a">Maison · Hugo</div><div class="b">État des lieux d'entrée</div><div class="c" style="color:#454853">15 janvier</div></div>
   <div class="abs" id="iczoom"></div>
  </div></div>
  <div class="abs" id="pop"><div id="popchk">✓</div><div class="a">Appartement T2 · Paul</div><div class="b">Restitution du dépôt</div><div class="c">avant le 3 mai</div><div class="d mono">Différences · délai 2 mois</div></div>
 </div></div>
 <div class="abs" id="sunband"></div>
</div>
<div class="abs" id="horizon" style="top:1960px"></div>

<!-- ===== S6 : fin ===== -->
<div id="s6" class="layer clip" data-start="20.55" data-duration="4.45" data-track-index="4" style="z-index:6">
 <div class="cam" id="s6room" style="filter:blur(16px)">{room(DAY, "k", False)}</div>
 <div id="s6bg"></div>
 <div class="cam" id="s6cam">
  <div class="abs" id="logo"><div id="logoic">{ICON.format(n=2)}</div><div id="wm">MoveSafe</div></div>
  <div class="abs" id="btn"><span id="btnt1">S'abonner</span><span id="btnt2" style="opacity:0">Abonné ✓</span></div>
  <div class="abs mono" id="url">movesafe-app.com</div>
  <div class="abs" id="src">Source : loi du 6 juillet 1989, art. 22</div>
  <div class="abs" id="ripple" style="opacity:0"></div>
  <div class="abs" id="cursor">{CURSOR}</div>
 </div>
 <div class="abs" id="tile"></div>
</div>

<!-- ===== puces (nuit) ===== -->
<div id="chips" class="layer clip" data-start="0" data-duration="16.4" data-track-index="5" style="z-index:30;overflow:visible">
 <div class="chip mono" id="chipL"><span id="jnum">J+0</span><span id="jtot">/60</span></div>
 <div class="chip mono" id="chipR"><span class="dot"></span>Règle #1</div>
</div>

{CAP_HTML}
<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="{OFF}" data-duration="21.7" data-track-index="20" data-volume="1"></audio>

<svg id="grain" viewBox="0 0 1080 1920" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1 0"/></filter><rect width="1080" height="1920" filter="url(#gn)"/></svg>
</div>

<script>
const tl = gsap.timeline({{ paused: true }});
const J = (v) => {{ document.getElementById("jnum").textContent = "J+" + Math.round(v); }};
const jt = {{ v: 0 }};
const IN = (s, t, from, d = .45, e = "expo.out") => tl.fromTo(s, from, {{ opacity: 1, x: 0, y: 0, scale: 1, filter: "blur(0px)", duration: d, ease: e }}, t);

/* ---------- lampe qui oscille (toute la nuit) ---------- */
["#nlamp", "#mlamp", "#qlamp"].forEach(id => {{
  tl.fromTo(id, {{ rotation: -2.2, svgOrigin: "540 -400" }}, {{ rotation: 2.2, duration: 3.2, ease: "sine.inOut", repeat: 4, yoyo: true }}, 0);
}});

/* ---------- S1 ---------- */
tl.set("#card", {{ rotationY: -13, rotationX: 7 }}, 0);
tl.set("#phone", {{ rotationY: -18, rotationX: 4, rotation: 2 }}, 0);
tl.fromTo("#ncam", {{ scale: 1.0, y: 0, rotation: -0.6, transformOrigin: "540px 840px" }}, {{ scale: 1.12, y: 20, rotation: 0.4, duration: 2.7, ease: "power1.inOut" }}, 0);
tl.fromTo("#laserp", {{ strokeDasharray: 4200, strokeDashoffset: 4200 }}, {{ strokeDashoffset: 0, duration: 2.3, ease: "power2.inOut" }}, 0.1);
tl.set(["#impact", "#kline", "#ktag"], {{ opacity: 0 }}, 0);
tl.set("#kline", {{ opacity: 1 }}, 4.2);
IN("#chipL", 0.0, {{ opacity: 0, y: -20 }}, .4);
IN("#chipR", 0.25, {{ opacity: 0, y: -20 }}, .4);
// les clés tombent du haut, traversent l'accroche, la caméra suit vers le sol
tl.to(["#hk1", "#hk2"], {{ opacity: 0, y: 60, filter: "blur(8px)", duration: .3, ease: "power3.in", stagger: .05 }}, 2.85);
tl.to("#laserp", {{ opacity: 0, duration: .4 }}, 2.9);
tl.fromTo("#keys", {{ x: 420, y: -300, rotation: -30 }}, {{ x: 400, y: 1250, rotation: 12, duration: .9, ease: "power2.in" }}, 2.75);
tl.to("#ncam", {{ scale: 1.32, y: -700, rotation: 0, duration: 1.0, ease: "power2.inOut" }}, 2.75);

/* ---------- S2 ---------- */
tl.to("#keys", {{ y: 1205, rotation: 4, duration: .16, ease: "power2.out" }}, 3.65);
tl.to("#keys", {{ y: 1250, rotation: 8, duration: .22, ease: "bounce.out" }}, 3.81);
tl.fromTo("#impact", {{ opacity: .9, scale: .3 }}, {{ opacity: 0, scale: 1.6, duration: .7, ease: "expo.out" }}, 3.65);
tl.fromTo("#klinep", {{ strokeDashoffset: 200 }}, {{ strokeDashoffset: 0, duration: .5, ease: "power2.out" }}, 4.2);
IN("#ktag", 4.3, {{ opacity: 0, y: 40, scale: .9 }}, .5);
tl.fromTo("#ncam", {{ rotation: 0 }}, {{ rotation: -1.2, duration: 3.0, ease: "power1.inOut" }}, 3.75);
tl.to("#ncam", {{ scale: 1.42, y: -760, duration: 2.6, ease: "power1.inOut" }}, 3.75);
tl.to("#ktag", {{ y: -14, duration: 1.4, ease: "sine.inOut" }}, 4.9);
// plongée dans l'anneau de la clé
tl.to("#kline", {{ opacity: 0, duration: .15 }}, 6.35);
tl.to("#ktag", {{ scale: 12, y: 60, borderRadius: 0, duration: .6, ease: "power3.in", transformOrigin: "50% 50%" }}, 6.45);
tl.to("#ktag div", {{ opacity: 0, duration: .15 }}, 6.45);
tl.fromTo("#s3white", {{ opacity: 1 }}, {{ opacity: 0, duration: .5, ease: "power2.out" }}, 7.05);

/* ---------- S3 ---------- */
tl.fromTo("#s3room", {{ scale: 1.25, x: 40 }}, {{ scale: 1.15, x: -40, duration: 5.2, ease: "none" }}, 7.05);
tl.fromTo("#s3cam", {{ rotationY: 8, scale: 1.04, transformOrigin: "540px 760px" }}, {{ rotationY: -6, scale: 1.0, duration: 5.0, ease: "power1.inOut" }}, 7.05);
tl.fromTo("#card", {{ opacity: 1, scale: 1.9, y: 140 }}, {{ scale: 1, y: 0, duration: .6, ease: "expo.out" }}, 7.05);
const typeV = (id, txt, t, cps = .035) => {{
  const o = {{ n: 0 }};
  tl.fromTo(o, {{ n: 0 }}, {{ n: txt.length, duration: txt.length * cps, ease: "none",
    onUpdate: () => {{ const k = Math.round(o.n); document.getElementById(id).innerHTML = txt.slice(0, k) + (k < txt.length ? '<span class="cur"></span>' : ''); }} }}, t);
}};
typeV("v1", "Bon état", 7.65); typeV("v2", "Rayure 12 cm", 8.15); typeV("v3", "Bon état", 8.75);
tl.fromTo("#r2hl", {{ opacity: 0, scale: 1.08 }}, {{ opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }}, 9.95);
IN("#vc1", 9.0, {{ opacity: 0, y: 60, scale: .9 }}, .45, "back.out(1.5)");
tl.to("#vc1", {{ opacity: .4, scale: .94, duration: .3 }}, 10.25);
IN("#vc2", 10.25, {{ opacity: 0, y: 60, scale: .9 }}, .45, "back.out(1.5)");
tl.to("#card", {{ y: -24, duration: 1.6, ease: "sine.inOut" }}, 10.3);
// la puce « 2 mois » se rétracte en point → centre du cadran
tl.to(["#card", "#vc1"], {{ opacity: 0, y: -80, filter: "blur(10px)", duration: .4, ease: "power3.in" }}, 11.55);
tl.to("#vc2", {{ x: -60, y: -378, duration: .45, ease: "power3.inOut" }}, 11.6);
tl.to("#vc2", {{ scale: .05, opacity: 0, duration: .22, ease: "power3.in" }}, 12.0);
tl.fromTo("#dot", {{ opacity: 0, scale: .4 }}, {{ opacity: 1, scale: 1, duration: .12 }}, 12.1);

/* ---------- S4 ---------- */
tl.fromTo("#s4room", {{ scale: 1.3, rotation: 2 }}, {{ scale: 1.2, rotation: -2, duration: 4.7, ease: "none" }}, 12.15);
tl.fromTo("#s4cam", {{ scale: .96, rotation: -2, transformOrigin: "540px 700px" }}, {{ scale: 1.04, rotation: 1.5, duration: 4.0, ease: "power1.inOut" }}, 12.15);
tl.fromTo("#dial", {{ scale: .04, opacity: 1 }}, {{ scale: 1, duration: .55, ease: "expo.out" }}, 12.2);
tl.fromTo("#tickg", {{ rotation: -30, svgOrigin: "0 0" }}, {{ rotation: 0, duration: 4.2, ease: "power2.out" }}, 12.2);
IN("#loyer", 12.7, {{ opacity: 0, x: -40 }}, .4);
const swap = (a, b, t) => {{
  tl.to(a, {{ opacity: 0, y: -30, filter: "blur(8px)", duration: .16, ease: "power3.in" }}, t);
  tl.fromTo(b, {{ opacity: 0, y: 40, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .3, ease: "expo.out" }}, t + .1);
}};
tl.fromTo("#dv0", {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .4, ease: "back.out(1.6)" }}, 12.5);
tl.fromTo("#dl0", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, 12.85);
["#dv1","#dv2","#dv3","#dl1","#dl2","#dl3"].forEach(s => tl.set(s, {{ opacity: 0 }}, 0));
const months = [13.8, 14.55, 15.3];
months.forEach((t, m) => {{
  for (let i = 0; i < 20; i++) tl.to(`#tk${{m * 20 + i}}`, {{ fill: "#FF6B47", duration: .05 }}, t + i * .028);
  swap(m === 0 ? "#dv0" : `#dv${{m}}`, `#dv${{m + 1}}`, t + .5);
  swap(m === 0 ? "#dl0" : `#dl${{m}}`, `#dl${{m + 1}}`, t + .5);
}});
tl.to("#chipL", {{ backgroundColor: "rgba(191,62,34,.85)", duration: .3 }}, 13.8);
// le cadran plonge sous l'horizon qui se lève → jour
tl.to("#dial", {{ y: 900, scale: 1.6, duration: .7, ease: "power3.in" }}, 16.0);
tl.to("#loyer", {{ opacity: 0, duration: .2 }}, 16.0);
tl.to("#chips", {{ opacity: 0, duration: .25 }}, 16.1);
tl.fromTo("#horizon", {{ y: 0 }}, {{ y: -2000, duration: .7, ease: "power2.inOut" }}, 16.1);
tl.fromTo("#day", {{ clipPath: "inset(1960px 0px 0px 0px)" }}, {{ clipPath: "inset(0px 0px 0px 0px)", duration: .7, ease: "power2.inOut" }}, 16.1);
tl.fromTo("#sunband", {{ y: 0, opacity: 1 }}, {{ y: -2440, duration: .7, ease: "power2.inOut" }}, 16.1);
tl.to("#horizon", {{ opacity: 0, duration: .15 }}, 16.75);

/* ---------- S5 ---------- */
tl.fromTo("#dcam", {{ scale: 1.15, y: 60, transformOrigin: "540px 840px" }}, {{ scale: 1.04, y: 0, duration: 4.9, ease: "power1.out" }}, 16.05);
tl.fromTo("#s5cam", {{ rotationY: 10, transformOrigin: "600px 700px" }}, {{ rotationY: -4, duration: 3.6, ease: "power1.inOut" }}, 16.05);
tl.fromTo("#phone", {{ y: 900 }}, {{ y: 0, duration: .75, ease: "expo.out" }}, 16.45);
["#ec1", "#ec2", "#ec3"].forEach((s, i) => IN(s, 17.05 + i * .25, {{ opacity: 0, x: 60 }}, .4));
tl.fromTo("#ec1ring", {{ opacity: 0, scale: 1.1 }}, {{ opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }}, 17.9);
tl.fromTo("#pop", {{ opacity: 0, x: 330, y: -380, scale: .62, rotationY: -30 }}, {{ opacity: 1, x: 0, y: 0, scale: 1, rotationY: -8, duration: .7, ease: "expo.out" }}, 18.2);
tl.fromTo("#popchk", {{ scale: 0 }}, {{ scale: 1, duration: .35, ease: "back.out(2)" }}, 18.85);
tl.to("#pop", {{ y: -18, duration: 1.4, ease: "sine.inOut" }}, 18.9);
// l'icône MoveSafe de l'écran envahit tout
tl.to("#pop", {{ opacity: 0, x: -80, filter: "blur(8px)", duration: .3, ease: "power3.in" }}, 20.0);
tl.fromTo("#iczoom", {{ opacity: 0, scale: 1, borderRadius: 14 }}, {{ opacity: 1, duration: .05 }}, 20.05);
tl.to("#iczoom", {{ scale: 34, borderRadius: 0, duration: .45, ease: "power3.in" }}, 20.05);
tl.to("#s5cam", {{ scale: 6, transformOrigin: "595px 705px", duration: .5, ease: "power3.in" }}, 20.12);

/* ---------- S6 ---------- */
tl.fromTo("#tile", {{ clipPath: "inset(0px 0px 0px 0px round 0px)" }}, {{ clipPath: "inset(470px 762px 1300px 168px round 34px)", duration: .6, ease: "expo.out" }}, 20.6);
tl.to("#tile", {{ opacity: 0, duration: .1 }}, 21.15);
tl.fromTo("#logoic", {{ opacity: 0 }}, {{ opacity: 1, duration: .05 }}, 21.1);
tl.fromTo("#s6cam", {{ scale: 1.0, transformOrigin: "540px 700px" }}, {{ scale: 1.06, duration: 4.4, ease: "power1.inOut" }}, 20.6);
tl.fromTo("#s6room", {{ scale: 1.2 }}, {{ scale: 1.1, duration: 4.4, ease: "none" }}, 20.6);
IN("#wm", 21.05, {{ opacity: 0, x: -50, filter: "blur(10px)" }}, .5);
IN("#btn", 21.45, {{ opacity: 0, y: 50, scale: .9 }}, .5, "back.out(1.4)");
IN("#url", 21.8, {{ opacity: 0, y: 20 }}, .4);
IN("#src", 22.1, {{ opacity: 0 }}, .4);
tl.fromTo("#cursor", {{ x: 1100, y: 1300 }}, {{ x: 760, y: 790, duration: .7, ease: "power3.out" }}, 22.1);
tl.to("#cursor", {{ scale: .85, duration: .08, transformOrigin: "0 0" }}, 22.85);
tl.to("#btn", {{ scale: .95, duration: .08 }}, 22.85);
tl.to("#cursor", {{ scale: 1, duration: .15 }}, 22.95);
tl.to("#btn", {{ scale: 1, duration: .3, ease: "back.out(2)" }}, 22.95);
tl.fromTo("#ripple", {{ opacity: 1, scale: .3 }}, {{ opacity: 0, scale: 4, duration: .6, ease: "expo.out" }}, 22.9);
tl.to("#btnt1", {{ opacity: 0, y: -20, duration: .15 }}, 22.95);
tl.fromTo("#btnt2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: .3, ease: "expo.out" }}, 23.05);
tl.to("#btn", {{ backgroundColor: "#13141A", boxShadow: "0 24px 50px rgba(19,20,26,.25), 0 0 0 10px rgba(19,20,26,.06)", duration: .3 }}, 23.0);
tl.to("#cursor", {{ x: 900, y: 1000, opacity: 0, duration: .6, ease: "power2.in" }}, 23.5);

/* ---------- compteur J+ (calculé depuis l'horloge, déterministe) ---------- */
const jAt = (t) => {{
  const r = (a, b, x) => Math.min(1, Math.max(0, (x - a) / (b - a)));
  if (t < {J1}) return 60 * Math.pow(r({J0}, {J1}, t), 2);
  if (t < {J2}) return 60;
  if (t < {J3}) return 0;
  return 60 + 90 * r({J3}, {J4}, t);
}};
tl.to({{ k: 0 }}, {{ k: 1, duration: {TOT}, ease: "none", onUpdate: () => J(jAt(tl.time())) }}, 0);

/* ---------- sous-titres ---------- */
{CAP_JS}

window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>
'''
def remap_js(js):
    js = re.sub(r"(\}\}?, )(\d+(?:\.\d+)?)\);", lambda m: f"{m.group(1)}{M(float(m.group(2))):.3f});", js)
    js = re.sub(r'IN\(("[^"]+"|\[[^\]]+\]), (\d+(?:\.\d+)?),', lambda m: f"IN({m.group(1)}, {M(float(m.group(2))):.3f},", js)
    js = re.sub(r'typeV\(("[^"]+"), ("[^"]+"), (\d+(?:\.\d+)?)\)', lambda m: f"typeV({m.group(1)}, {m.group(2)}, {M(float(m.group(3))):.3f})", js)
    js = js.replace("const months = [13.8, 14.55, 15.3];", "const months = [%.3f, %.3f, %.3f];" % (M(13.8), M(14.55), M(15.3)))
    js = js.replace("IN(s, 17.05 + i * .25,", "IN(s, %.3f + i * .22," % M(17.05))
    return js
a = HTML.index("/* ---------- lampe"); b = HTML.index("/* ---------- sous-titres")
HTML = HTML[:a] + remap_js(HTML[a:b]) + HTML[b:]
def remap_clip(m):
    st, du = float(m.group(1)), float(m.group(2))
    return f'data-start="{M(st):.3f}" data-duration="{M(st + du) - M(st):.3f}"'
HTML = re.sub(r'data-start="([\d.]+)" data-duration="([\d.]+)" data-track-index="([0-5])"', lambda m: remap_clip(m) + f' data-track-index="{m.group(3)}"', HTML)
HTML = HTML.replace('data-duration="25" data-width', f'data-duration="{TOTAL}" data-width')
OUT.write_text(HTML, encoding="utf-8")
print("ok", OUT)
