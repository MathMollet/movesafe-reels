"""Personnages « Sur le terrain » : 3 pistes, SVG animables (groupes nommés : tete, sourcils, paupieres, bouche, bras)."""
import pathlib
DEFS='''<defs>
<radialGradient id="sk1" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#F6CDAE"/><stop offset=".65" stop-color="#E5AA86"/><stop offset="1" stop-color="#B97A5C"/></radialGradient>
<radialGradient id="sk2" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#C98F68"/><stop offset=".65" stop-color="#A96F4B"/><stop offset="1" stop-color="#77482F"/></radialGradient>
<radialGradient id="sk3" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#FBDCC4"/><stop offset=".65" stop-color="#EDBB9B"/><stop offset="1" stop-color="#C58A6B"/></radialGradient>
<linearGradient id="s1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4A5268"/><stop offset="1" stop-color="#252A38"/></linearGradient>
<linearGradient id="s2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F0E7D6"/><stop offset="1" stop-color="#B9AB92"/></linearGradient>
<linearGradient id="s3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C8596"/><stop offset="1" stop-color="#474E5E"/></linearGradient>
<linearGradient id="co" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF8A66"/><stop offset="1" stop-color="#E4512D"/></linearGradient>
<linearGradient id="or" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3D68A"/><stop offset="1" stop-color="#B58A35"/></linearGradient>
<filter id="om" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#000" flood-opacity=".4"/></filter></defs>'''
def eye(x,y,r=34,look=(0,4),lid=.45,skin="#D99C78"):
    c=f"e{x}{y}"
    return f'''<clipPath id="{c}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF8"/>
    <g clip-path="url(#{c})"><g class="regard"><circle cx="{x+look[0]}" cy="{y+look[1]}" r="{r*.42}" fill="#1B1C22"/><circle cx="{x+look[0]-5}" cy="{y+look[1]-6}" r="{r*.13}" fill="#fff"/></g>
    <g class="paupieres"><rect x="{x-r}" y="{y-r-80}" width="{2*r}" height="{2*r*lid+80}" fill="{skin}"/><rect x="{x-r}" y="{y-r+2*r*lid-5}" width="{2*r}" height="6" fill="#5B3324" opacity=".75"/></g></g>
    <path d="M{x-r*.8} {y+r+9} Q{x} {y+r+22} {x+r*.8} {y+r+9}" stroke="#7E4A36" stroke-width="5" fill="none" opacity=".45" stroke-linecap="round"/>'''
def key(x,y,a,s=1,f="url(#or)"):
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0 6 a22 22 0 1 0 .1 0z M0 18 a10 10 0 1 1 -.1 0z" fill="{f}" fill-rule="evenodd"/><rect x="-6" y="48" width="12" height="70" rx="4" fill="{f}"/><rect x="4" y="88" width="17" height="9" fill="{f}"/><rect x="4" y="104" width="12" height="9" fill="{f}"/></g>'
# 1. Marc : l'agent au trousseau
marc=f'''<g filter="url(#om)">
<path d="M95 900 C95 660 150 590 235 570 L365 570 C450 590 505 660 505 900Z" fill="url(#s1)"/>
<path d="M240 566 L300 690 L360 566Z" fill="#F8F5EE"/><path d="M285 600 h30 l10 30 -10 130 -15 26 -15 -26 -10 -130z" fill="url(#co)"/>
<path d="M235 570 L205 640 L262 662 L292 742Z M365 570 L395 640 L338 662 L308 742Z" fill="#343A4B"/>
<rect x="258" y="500" width="84" height="92" rx="34" fill="#C98B69"/></g>
<g class="tete" filter="url(#om)"><ellipse cx="164" cy="360" rx="26" ry="38" fill="#D79A77"/><ellipse cx="436" cy="360" rx="26" ry="38" fill="#C68763"/>
<path d="M168 300 C168 170 230 130 300 130 C370 130 432 170 432 300 L428 420 C420 510 360 550 300 550 C240 550 180 510 172 420Z" fill="url(#sk1)"/>
<path d="M158 318 C150 190 190 96 320 88 C420 84 452 160 442 318 C430 262 414 232 396 212 C330 232 250 226 214 190 C196 230 172 262 158 318Z" fill="#3B2A24"/>
<path d="M214 190 C236 140 290 108 352 112" stroke="#5A4136" stroke-width="8" fill="none" stroke-linecap="round"/>
{eye(240,352)}{eye(360,352)}
<g class="sourcils" fill="none" stroke="#3B2A24" stroke-width="16" stroke-linecap="round"><path d="M204 300 L272 296"/><path d="M328 278 L398 292"/></g>
<path d="M300 366 q-26 54 -6 66 q16 8 28 -4" fill="none" stroke="#A9684A" stroke-width="9" stroke-linecap="round"/>
<path class="bouche" d="M258 482 L344 478" stroke="#6E3527" stroke-width="10" stroke-linecap="round"/><ellipse class="parle" cx="301" cy="482" rx="34" ry="4" fill="#4A1C16"/></g>
<g class="bras" filter="url(#om)"><path d="M520 900 C560 790 552 690 500 610" stroke="url(#s1)" stroke-width="84" fill="none" stroke-linecap="round"/><path d="M516 640 L478 580" stroke="#F8F5EE" stroke-width="70"/>
<g class="trousseau" transform="translate(-24 0)"><circle cx="452" cy="636" r="72" fill="none" stroke="url(#or)" stroke-width="11"/>
{key(392,676,46)}{key(412,694,28,1.08,"#C9CDD6")}{key(438,704,11,1.12)}{key(464,706,-6,1.05,"url(#co)")}{key(490,698,-22,1.08,"#C9CDD6")}{key(510,680,-40,1)}</g>
<rect x="404" y="520" width="98" height="84" rx="38" fill="url(#sk1)"/><path d="M420 546 h54 M418 568 h56" stroke="#B97A5C" stroke-width="5" stroke-linecap="round"/></g>'''
# 2. Sophie : la gestionnaire
sophie=f'''<g filter="url(#om)">
<path d="M100 900 C100 680 160 600 240 580 L360 580 C440 600 500 680 500 900Z" fill="url(#s2)"/>
<path d="M236 580 L300 720 L364 580Z" fill="#2A2C36"/><path d="M236 580 L200 660 L254 680 L290 800Z M364 580 L400 660 L346 680 L310 800Z" fill="#D8CBB2"/>
<rect x="262" y="506" width="76" height="92" rx="32" fill="#8E5A3B"/></g>
<g class="tete" filter="url(#om)"><circle cx="312" cy="96" r="66" fill="#1E1715"/><path d="M262 92 a52 52 0 0 1 90 -22" stroke="#4A3A34" stroke-width="7" fill="none" stroke-linecap="round"/>
<g transform="rotate(-32 312 90)"><rect x="196" y="82" width="230" height="16" rx="6" fill="url(#co)"/><path d="M426 82 l30 8 -30 8z" fill="#F1D3AE"/><rect x="186" y="82" width="22" height="16" fill="#F3EFE6"/></g>
<path d="M166 312 C166 180 230 138 300 138 C370 138 434 180 434 312 C434 440 386 552 300 552 C214 552 166 440 166 312Z" fill="url(#sk2)"/>
<path d="M154 372 C136 210 204 116 304 116 C404 116 464 210 446 372 C436 300 410 246 352 222 C290 262 206 262 176 292 C166 316 160 340 154 372Z" fill="#1E1715"/>
{eye(238,360,34,(6,2),.38,"#B0764F")}{eye(362,360,34,(6,2),.38,"#B0764F")}
<g fill="none" stroke="#14151A" stroke-width="11"><rect x="184" y="312" width="108" height="92" rx="34"/><rect x="308" y="312" width="108" height="92" rx="34"/><path d="M292 346 q8 -8 16 0"/></g>
<g class="sourcils" fill="none" stroke="#1E1715" stroke-width="13" stroke-linecap="round"><path d="M200 296 L276 288"/><path d="M326 268 Q364 256 402 282"/></g>
<path d="M300 380 q-20 46 -2 56 q12 6 22 -2" fill="none" stroke="#6B3F28" stroke-width="8" stroke-linecap="round"/>
<path class="bouche" d="M262 488 Q300 478 336 490" stroke="#8C2F22" stroke-width="12" stroke-linecap="round" fill="none"/><ellipse class="parle" cx="299" cy="488" rx="33" ry="4" fill="#4A1C16"/>
<circle cx="176" cy="420" r="11" fill="url(#or)"/></g>
<g class="bras" filter="url(#om)"><g transform="rotate(9 450 400)"><rect x="424" y="296" width="54" height="200" rx="16" fill="#3E4252"/><rect x="430" y="306" width="8" height="180" rx="4" fill="#7B8196"/></g>
<path d="M512 900 C566 760 552 640 490 520" stroke="url(#s2)" stroke-width="80" fill="none" stroke-linecap="round"/><rect x="420" y="434" width="88" height="84" rx="38" fill="url(#sk2)"/><path d="M430 456 h44 M430 478 h46" stroke="#77482F" stroke-width="5" stroke-linecap="round"/>
<g transform="rotate(-5 170 800)"><rect x="40" y="792" width="268" height="24" rx="5" fill="#FBF9F4"/><rect x="52" y="764" width="250" height="26" rx="5" fill="url(#co)"/><rect x="36" y="738" width="262" height="24" rx="5" fill="#E9E2D3"/><rect x="58" y="710" width="240" height="26" rx="5" fill="#59627A"/><rect x="44" y="684" width="256" height="24" rx="5" fill="#FBF9F4"/><path d="M220 684 l26 -26 46 10 -6 16z" fill="#FFE07A"/></g>
<path d="M96 900 C60 860 70 830 150 826" stroke="url(#s2)" stroke-width="74" fill="none" stroke-linecap="round"/><rect x="150" y="794" width="92" height="66" rx="32" fill="url(#sk2)"/></g>'''
# 3. Léo : premier état des lieux
leo=f'''<g filter="url(#om)">
<path d="M50 900 C44 690 110 600 226 588 L374 588 C490 600 556 690 550 900Z" fill="url(#s3)"/>
<path d="M238 586 L300 676 L362 586Z" fill="#F8F5EE"/><path d="M226 588 L190 676 L256 690 L294 800Z M374 588 L410 676 L344 690 L306 800Z" fill="#5D6575"/>
<path d="M288 612 h24 l8 22 -8 80 -12 18 -12 -18 -8 -80z" fill="#2A2C36"/>
<rect x="266" y="512" width="68" height="92" rx="30" fill="#D49A7A"/></g>
<g class="tete" filter="url(#om)"><ellipse cx="160" cy="372" rx="36" ry="46" fill="#E3AB8A"/><ellipse cx="440" cy="372" rx="36" ry="46" fill="#D39877"/>
<path d="M170 330 C170 210 226 160 300 160 C374 160 430 210 430 330 C430 470 380 556 300 556 C220 556 170 470 170 330Z" fill="url(#sk3)"/>
<path d="M156 330 C140 210 188 130 262 122 L250 84 L300 116 L330 74 L346 120 C420 134 462 214 444 330 C432 286 420 262 398 246 L372 270 L352 236 L318 268 L292 234 L258 268 L238 236 L200 262 C178 280 166 300 156 330Z" fill="#B4562B"/>
{eye(236,366,44,(0,-2),.06,"#E3AB8A")}{eye(364,366,44,(0,-2),.06,"#E3AB8A")}
<g class="sourcils" fill="none" stroke="#8C3F1C" stroke-width="13" stroke-linecap="round"><path d="M192 304 Q226 276 266 288"/><path d="M334 288 Q374 276 408 304"/></g>
<path d="M300 408 q-14 28 0 36 q10 5 18 -2" fill="none" stroke="#B87553" stroke-width="8" stroke-linecap="round"/>
<path class="bouche" d="M262 494 Q300 520 338 494 Q300 500 262 494Z" fill="#7A2E22" stroke="#7A2E22" stroke-width="7" stroke-linejoin="round"/>
<g fill="#C9744A" opacity=".5"><circle cx="206" cy="436" r="5"/><circle cx="224" cy="446" r="5"/><circle cx="190" cy="448" r="5"/><circle cx="394" cy="436" r="5"/><circle cx="376" cy="446" r="5"/><circle cx="410" cy="448" r="5"/></g></g>
<path d="M226 600 L270 770 M374 600 L330 770" stroke="url(#co)" stroke-width="12"/>
<g class="bras" filter="url(#om)"><g transform="rotate(-4 300 800)"><rect x="150" y="730" width="300" height="230" rx="16" fill="#8A6242"/><rect x="170" y="756" width="260" height="210" fill="#FBF9F4"/><rect x="246" y="714" width="108" height="36" rx="10" fill="#C9CDD6"/><g stroke="#CFC8B8" stroke-width="9" stroke-linecap="round"><path d="M194 790 h130 M194 822 h180 M194 854 h110 M194 886 h160"/></g><path d="M350 846 l14 16 30 -38" stroke="#FF6B47" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<path d="M44 900 C40 850 80 830 128 836" stroke="url(#s3)" stroke-width="96" fill="none" stroke-linecap="round"/><path d="M556 900 C560 850 520 830 472 836" stroke="url(#s3)" stroke-width="96" fill="none" stroke-linecap="round"/>
<rect x="136" y="810" width="64" height="56" rx="26" fill="url(#sk3)"/><rect x="402" y="800" width="64" height="56" rx="26" fill="url(#sk3)"/></g>'''
CH=[("1","Marc","L'agent. Il a tout vu, surtout des caves.","« Le trousseau. 14 clés. Aucune n'ouvre la cave. »",marc),
    ("2","Sophie","La gestionnaire. Tout, en même temps.","« RAS ? Il a écrit RAS ? Il manque un mur. »",sophie),
    ("3","Léo","Le nouveau. Premier état des lieux.","« J'ai mis “bon état” partout. C'est bien, non ? »",leo)]
def html():
    cols="".join(f'''<div class="c"><div class="lamp"></div><svg viewBox="0 0 600 900" class="p">{DEFS if i==0 else ""}{s}</svg><div class="bas"></div>
    <div class="n">{n}</div><div class="t"><h2>{nom}</h2><p>{role}</p><q>{rep}</q></div></div>''' for i,(n,nom,role,rep,s) in enumerate(CH))
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:ID;font-weight:900;src:url("../regle-03-vetuste/assets/fonts/InterDisplay-Black.otf")}}
*{{margin:0;box-sizing:border-box}}body{{width:2160px;height:1300px;background:#0F0F14;display:flex;gap:18px;padding:18px;font-family:Inter,sans-serif}}
.c{{position:relative;flex:1;border-radius:36px;overflow:hidden;background:linear-gradient(180deg,#2C2933 0%,#211F29 62%,#15141B 62.3%,#111016 100%)}}
.c::before{{content:"";position:absolute;left:90px;top:120px;width:200px;height:560px;border:5px solid rgba(255,107,71,.32);border-bottom:0}}
.c::after{{content:"";position:absolute;inset:0;border-radius:36px;box-shadow:inset 0 0 150px rgba(0,0,0,.55);pointer-events:none}}
.lamp{{position:absolute;left:-10%;top:-20%;width:120%;height:80%;background:radial-gradient(circle at 50% 30%,rgba(255,178,120,.38),rgba(255,150,90,0) 62%)}}
.p{{position:absolute;left:50%;top:14px;width:640px;overflow:visible;transform:translateX(-50%)}}
.bas{{position:absolute;left:0;right:0;bottom:0;height:440px;background:linear-gradient(180deg,rgba(15,15,20,0),rgba(15,15,20,.98) 30%)}}
.n{{position:absolute;left:34px;top:30px;width:72px;height:72px;border-radius:50%;background:#FF6B47;color:#fff;font:900 40px ID;display:flex;align-items:center;justify-content:center}}
.t{{position:absolute;left:44px;right:44px;bottom:50px;color:#fff}}h2{{font:900 84px/1 ID;letter-spacing:-.03em}}p{{font-size:33px;font-weight:600;color:#CFCBD6;margin:14px 0 22px}}q{{quotes:none;display:block;font-size:35px;line-height:1.3;font-weight:600;border-left:7px solid #FF6B47;padding-left:20px;min-height:92px}}</style>{cols}'''
if __name__=="__main__": pathlib.Path("planche.html").write_text(html(),encoding="utf-8")
