"""Marc et Sophie, épisode 1 : « Bon état… autour. » (série « Sur le terrain »). Lancer son.py puis build.py."""
import json,sys,pathlib
sys.path.insert(0,'../personnage'); import perso
H=pathlib.Path(__file__).parent; T=27.0; N=13.75; env=json.load(open(H/'env.json'))
CAPS=[(.45,1.38,[("Marc ?",.45,0)]),(1.42,2.95,[("L'état",1.42,0),("des lieux",1.75,0),("du 12.",2.05,0)]),(2.97,4.75,[("Pour le salon,",2.97,0),("t'as mis",3.7,0),("quoi ?",4.02,0)]),
 (5.32,6.42,[("Bon état.",5.32,1)]),(6.66,8.3,[("Et le",6.66,0),("trou",6.88,1),("dans le mur ?",7.08,0)]),
 (9.55,11.62,[("Bon état…",9.6,0),("autour.",10.9,1)]),(12.0,13.15,[("Autour.",12.02,1)]),
 (13.6,14.98,[("Une ligne",13.62,1),("par élément.",14.06,0)]),(15.0,15.86,[("Un",15.0,0),("état.",15.18,1)]),(15.9,17.1,[("Une",15.92,0),("photo datée.",16.08,1)]),
 (17.2,18.24,[("Et à la sortie,",17.2,0)]),(18.26,19.42,[("plus personne",18.28,0),("ne cherche",19.06,0)]),(19.44,20.6,[("le trou.",19.46,1)]),
 (20.8,22.0,[("Les règles",20.82,0),("de la location",21.25,0)]),(22.02,23.4,[("en",22.02,0),("30 secondes.",22.22,1)]),(23.5,24.7,[("Abonnez-vous.",23.52,1)]),
 (25.15,T,[("Le compte est",25.17,0),("en bon état.",25.58,1)])]
JOUR=7
ch,js=[],[]
for i,(a,b,ws) in enumerate(CAPS):
    sp=[]
    for k,(t,at,hl) in enumerate(ws):
        w=f"c{i}w{k}"; sp.append(f'<span class="cw hl" id="{w}"><i id="{w}b"></i><b>{t}</b></span>' if hl else f'<span class="cw" id="{w}">{t}</span>')
        js.append(f'tl.fromTo("#{w}",{{opacity:0,y:14,filter:"blur(5px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.14,ease:"power3.out"}},{at});')
        if hl: js.append(f'tl.fromTo("#{w}b",{{scaleX:0}},{{scaleX:1,duration:.22,ease:"expo.out"}},{at+.03:.2f});')
    ch.append(f'<div class="cap{" l" if i>=JOUR else ""} clip" data-start="{a}" data-duration="{b-a:.2f}" data-track-index="{10+i%2}">{" ".join(sp)}</div>')
binders="".join(f'<rect x="{x}" y="{y+(60-h)}" width="{w}" height="{h+90}" rx="5" fill="{c}"/><rect x="{x+w/2-8}" y="{y+(60-h)+26}" width="16" height="44" rx="3" fill="#F6F1E6" opacity=".55"/>' for x,y,w,h,c in
 [(70,250,46,60,"#FF6B47"),(122,250,40,40,"#59627A"),(168,250,52,56,"#8C7B62"),(226,250,40,30,"#3F4658"),(272,250,46,60,"#C24A2A"),(70,520,40,44,"#59627A"),(116,520,52,60,"#A8977B"),(174,520,40,36,"#FF6B47"),(228,520,46,58,"#3F4658")])
city="".join(f'<rect x="{770+(i*37)%240}" y="{300+(i*61)%330}" width="12" height="16" fill="#FFC98A" opacity="{.25+.1*(i%5)}"/>' for i in range(26))
HOLE="M2958 520 L3010 486 L3046 502 L3108 462 L3150 494 L3216 486 L3238 540 L3290 566 L3268 628 L3302 690 L3256 736 L3250 800 L3184 806 L3140 850 L3082 818 L3016 832 L2990 770 L2934 742 L2952 676 L2916 612 Z"
import re
MB=re.sub(r'(id="|url\(#|href="#)([\w-]+)',r'\1\2_b',perso.DEFS+perso.marc)  # identifiants propres : les masques du premier Marc sont cachés à la fin
LOGO='<img src="assets/logo-movesafe.png" alt="" style="display:block;width:100%;height:100%;border-radius:23%"/>'
TROU=f'<path d="{HOLE}" fill="#B9A992" transform="translate(-9 -9)"/><path d="{HOLE}" fill="#15161D"/><g stroke="#5B5248" stroke-width="5" fill="none" stroke-linecap="round"><path d="M2920 612 l-46 -22 -20 14 -34 -26"/><path d="M3300 690 l52 14 20 38"/><path d="M3108 462 l-10 -56 24 -30"/><path d="M3140 850 l12 52 -20 34"/></g>'
CHAT=f'<clipPath id="hc2"><path d="{HOLE}"/></clipPath><g clip-path="url(#hc2)"><g class="chat2"><path d="M3040 790 C3030 690 3050 650 3066 630 L3062 586 L3096 612 Q3110 608 3124 612 L3158 586 L3154 630 C3172 652 3190 690 3180 790Z" fill="#4A5372"/><g class="yx2" fill="#FFD24D"><ellipse cx="3090" cy="654" rx="13" ry="15"/><ellipse cx="3130" cy="654" rx="13" ry="15"/><rect x="3087" y="642" width="6" height="24" rx="3" fill="#14151A"/><rect x="3127" y="642" width="6" height="24" rx="3" fill="#14151A"/></g></g></g>'
VI=f'<svg width="230" height="230" viewBox="2820 370 580 580"><rect x="2820" y="370" width="580" height="580" fill="#F1E7D2"/>{TROU}{CHAT}</svg>'
html=f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"/><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:"Inter Display";font-weight:900;src:url("assets/fonts/InterDisplay-Black.otf")}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#121117}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif}}
#cam,#sc{{position:absolute;left:0;top:0}}#sc{{overflow:visible}}
.per{{position:absolute;width:680px;height:1020px;overflow:visible}}
#lum{{position:absolute;inset:0;background:radial-gradient(circle 1000px at 50% 34%,rgba(255,176,116,.17),rgba(255,150,90,.03) 48%,rgba(5,5,9,.62) 100%)}}
#ft{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,11,16,0) 56%,rgba(12,11,16,.95) 63.5%,#0D0C11 67%)}}
.cap{{position:absolute;left:90px;width:900px;top:1212px;text-align:center;font-weight:600;font-size:54px;color:#fff}}.cw{{display:inline-block;position:relative}}.hl{{padding:0 12px}}.hl i{{position:absolute;left:0;right:0;top:3px;bottom:0;background:#FF6B47;border-radius:5px;transform-origin:0 50%}}.hl b{{position:relative;font-weight:600}}
.chip{{position:absolute;top:300px;height:64px;padding:0 26px;border-radius:32px;display:flex;align-items:center;gap:14px;background:rgba(32,33,41,.9);border:1.5px solid rgba(255,255,255,.1);color:#E9E9EE;font:400 30px "DejaVu Sans Mono",monospace}}.dot{{width:16px;height:16px;border-radius:50%;background:#FF6B47}}
.cap.l{{color:#13141A}}.cap.l .hl b{{color:#fff}}
#jour,#fin,#dcam{{position:absolute;inset:0}}#jour,#fin{{background:linear-gradient(180deg,#FBF6EA,#EFE6D3)}}#dcam{{transform-origin:0 0}}
.fl{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(248,242,229,0) 57%,rgba(248,242,229,.96) 62.5%,#F7F0E1 66%)}}
#dsvg{{position:absolute;left:0;top:0;overflow:visible}}
#tel{{position:absolute;left:455px;top:290px;width:560px;height:1010px;border-radius:80px;background:#16171C;padding:17px;box-shadow:0 60px 90px rgba(80,55,25,.35)}}
#ecr{{position:relative;width:100%;height:100%;border-radius:64px;background:#F6F4F0;overflow:hidden;color:#13141A}}
#enc{{position:absolute;left:50%;top:15px;width:130px;height:32px;margin-left:-65px;border-radius:16px;background:#16171C}}
#ent{{position:absolute;left:30px;top:70px;display:flex;align-items:center;gap:18px;font-weight:800;font-size:44px}}#ent div{{width:68px;height:68px}}
.li{{position:absolute;left:22px;right:22px;height:112px;background:#fff;border-radius:26px;display:flex;align-items:center;padding:0 24px;font-weight:700;font-size:36px;box-shadow:0 8px 20px rgba(19,20,26,.08)}}
.li b{{position:absolute;right:22px;font-size:29px;padding:9px 16px;border-radius:14px}}.ok{{background:#E3F3EA;color:#1F7A49}}.ko{{background:#FFE9E3;color:#BF3E22}}
.vig{{position:absolute;width:230px;height:290px;background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 14px 30px rgba(19,20,26,.18)}}.vig svg{{position:absolute;left:0;top:0}}.vig span{{position:absolute;left:0;right:0;bottom:12px;text-align:center;font-weight:700;font-size:27px}}
#ph0{{position:absolute;left:52px;top:430px;width:420px;height:500px;background:#fff;border-radius:16px;box-shadow:0 30px 60px rgba(80,55,25,.3);overflow:hidden}}#ph0 svg{{position:absolute;left:0;top:0}}#ph0 span{{position:absolute;left:0;right:0;bottom:16px;text-align:center;font-weight:800;font-size:46px;color:#13141A}}
#flash{{opacity:0;position:absolute;inset:0;background:#fff}}#ident{{position:absolute;left:22px;right:22px;top:640px;height:104px;border-radius:26px;background:#2E9E62;color:#fff;font-weight:800;font-size:42px;display:flex;align-items:center;justify-content:center}}
#icz{{position:absolute;left:50px;top:378px;width:68px;height:68px;border-radius:15px;background:linear-gradient(135deg,#FF8A2A,#FF4A22)}}
#fin .a{{position:absolute}}#tuile{{inset:0;background:linear-gradient(135deg,#FF8A2A,#FF4A22)}}#lo{{left:206px;top:300px;display:flex;align-items:center;gap:26px;color:#13141A;font-weight:800;font-size:106px;letter-spacing:-.035em}}#lo div{{width:130px;height:130px}}
#bt{{left:270px;top:476px;width:540px;height:112px;border-radius:30px;background:#FF6B47;color:#fff;font-weight:700;font-size:46px}}#bt span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
#so2{{left:0;width:1080px;top:612px;text-align:center;font:400 27px "DejaVu Sans Mono",monospace;color:#676B75;line-height:1.4}}
#tampon{{left:662px;top:760px;padding:12px 26px;border:9px solid #2E9E62;border-radius:18px;color:#2E9E62;font-weight:900;font-size:54px;letter-spacing:.02em;font-family:"Inter Display";background:rgba(251,246,234,.8)}}
#acc{{position:absolute;left:110px;top:290px;width:860px;padding:26px 30px 30px;border-radius:30px;background:#FBF6EA;color:#13141A;text-align:center;font:900 72px/1.16 "Inter Display";letter-spacing:-.025em;box-shadow:0 26px 60px rgba(0,0,0,.45)}}#acc b{{display:inline-block;margin-top:8px;padding:2px 20px 6px;border-radius:12px;background:#FF6B47;color:#fff}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920" data-motion-blur="on">
<div class="clip" data-start="0" data-duration="{N}" data-track-index="0" style="position:absolute;inset:0"><div id="cam">
<svg id="sc" width="10" height="10">{perso.DEFS}<defs><linearGradient id="mu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#332F3C"/><stop offset="1" stop-color="#24222C"/></linearGradient><radialGradient id="ho" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#0A0D16"/><stop offset="1" stop-color="#05060A"/></radialGradient><clipPath id="hc"><path d="{HOLE}"/></clipPath></defs>
<rect x="-900" y="-500" width="2300" height="1720" fill="url(#mu)"/><rect x="-900" y="1220" width="2300" height="900" fill="#17161D"/>
<g>{binders}<rect x="50" y="400" width="300" height="16" rx="4" fill="#6B5644"/><rect x="50" y="670" width="300" height="16" rx="4" fill="#6B5644"/></g>
<rect x="752" y="230" width="290" height="440" rx="8" fill="#141A2B" stroke="#4B4553" stroke-width="14"/>{city}<rect id="aube" x="752" y="230" width="290" height="440" fill="#FBF1DD" opacity="0"/><path d="M897 230 V670 M752 450 H1042" stroke="#4B4553" stroke-width="10"/>
<rect x="1400" y="-500" width="560" height="2620" fill="#0E0D12"/>
<rect x="1960" y="-500" width="2100" height="1720" fill="url(#mu)"/><rect x="1960" y="1220" width="2100" height="900" fill="#17161D"/><path d="M1960 1220 H4060" stroke="#FF6B47" stroke-width="5" opacity=".7"/><path d="M2080 1220 V420 H2300 V1220" fill="#201E28" stroke="#FF6B47" stroke-width="5" opacity=".75"/><circle cx="2276" cy="840" r="9" fill="#FF6B47"/>
<g id="amp"><path d="M2700 -500 V210" stroke="#0E0D12" stroke-width="8"/><circle cx="2700" cy="238" r="32" fill="#FFD9A8"/><circle cx="2700" cy="238" r="90" fill="#FFC98A" opacity=".16"/></g>
<g transform="translate(270 0)"><g id="trou"><path d="{HOLE}" fill="#8A7F78" transform="translate(-9 -9)"/><path d="{HOLE}" fill="url(#ho)"/>
<g clip-path="url(#hc)"><g fill="#8E4B36"><rect x="2900" y="742" width="96" height="40"/><rect x="3006" y="786" width="96" height="40"/><rect x="2930" y="786" width="66" height="40"/><rect x="3190" y="742" width="90" height="40"/><rect x="3130" y="786" width="96" height="40"/><rect x="2930" y="500" width="70" height="38"/><rect x="3230" y="540" width="70" height="38"/></g>
<g id="chat"><path d="M3040 790 C3030 690 3050 650 3066 630 L3062 586 L3096 612 Q3110 608 3124 612 L3158 586 L3154 630 C3172 652 3190 690 3180 790Z" fill="#1D2130"/><g id="yx" fill="#FFD24D"><ellipse cx="3090" cy="654" rx="13" ry="15"/><ellipse cx="3130" cy="654" rx="13" ry="15"/><rect x="3087" y="642" width="6" height="24" rx="3" fill="#14151A"/><rect x="3127" y="642" width="6" height="24" rx="3" fill="#14151A"/></g></g></g>
<g stroke="#15141A" stroke-width="5" fill="none" stroke-linecap="round"><path d="M2920 612 l-46 -22 -20 14 -34 -26"/><path d="M3300 690 l52 14 20 38"/><path d="M3108 462 l-10 -56 24 -30"/><path d="M3140 850 l12 52 -20 34"/></g>
<g fill="#6E645F"><path d="M2960 1206 l50 -20 40 24z M3080 1210 l34 -34 44 36z M3190 1212 l22 -16 30 18z"/><circle cx="3036" cy="1212" r="9"/><circle cx="3174" cy="1208" r="7"/></g></g>
<path id="cer" d="M3110 408 C3300 396 3376 520 3362 668 C3350 830 3230 912 3090 902 C2930 892 2850 780 2862 636 C2874 500 2960 410 3150 416" fill="none" stroke="#FF6B47" stroke-width="15" stroke-linecap="round"/></g>
<g id="onde" fill="none" stroke="#FF6B47" stroke-width="10" stroke-linecap="round"><path d="M760 520 C1000 380 1200 700 1440 540 S1900 400 2160 560"/></g></svg>
<svg class="per" id="so" viewBox="0 0 600 900" style="left:200px;top:300px">{perso.sophie}</svg><svg class="per" id="ma" viewBox="0 0 600 900" style="left:2200px;top:300px">{perso.marc}</svg>
</div><div id="lum"></div><div id="ft"></div></div>
<div class="clip" data-start="0" data-duration="13.2" data-track-index="5" style="position:absolute;inset:0"><div class="chip" style="left:110px"><span id="qui">Sophie, au bureau</span></div><div class="chip" style="right:110px"><span class="dot"></span>Sur le terrain</div></div>
<div class="clip" id="jour" data-start="13.28" data-duration="7.5" data-track-index="1"><div id="dcam">
<svg id="dsvg" width="10" height="10"><rect x="-900" y="-600" width="3000" height="1830" fill="#FBF4E4"/><rect x="-900" y="1230" width="3000" height="1200" fill="#E7DAC0"/><path d="M-900 1230 H2100" stroke="#FF6B47" stroke-width="5"/><path id="ray" d="M-300 -600 L300 -600 L900 1230 L100 1230Z" fill="#fff" opacity=".6"/><g transform="translate(262 640) scale(.72) translate(-3112 -656)">{TROU}</g>
<g id="vis" fill="none" stroke="#FF6B47" stroke-width="12" stroke-linecap="round"><path d="M70 520 V460 H130 M394 460 H454 V520 M454 760 V820 H394 M130 820 H70 V760"/></g></svg>
<div id="tel"><div id="ecr"><div id="enc"></div><div id="ent"><div>{LOGO}</div>Salon</div>
<div class="li" id="l0" style="top:170px">Mur du fond<b class="ko" id="e0">Trou</b></div><div class="li" id="l1" style="top:300px">Sol<b class="ok" id="e1">Bon état</b></div><div class="li" id="l2" style="top:430px">Fenêtre<b class="ok" id="e2">Bon état</b></div><div class="li" id="l3" style="top:560px">Porte<b class="ok" id="e3">Bon état</b></div>
<div class="vig" id="v0" style="left:22px;top:320px">{VI}<span>Entrée 12/12</span></div><div class="vig" id="v1" style="right:22px;top:320px">{VI}<span>Sortie</span></div><div id="ident">Identique ✓</div></div></div>
<div id="ph0"><svg width="420" height="420" viewBox="2820 370 580 580"><rect x="2820" y="370" width="580" height="580" fill="#F1E7D2"/>{TROU}</svg><span>12/12/2026</span></div>
<div id="icz"></div></div><div class="fl"></div><div id="flash"></div></div>
<div class="clip" id="fin" data-start="20.7" data-duration="6.3" data-track-index="2"><svg class="per" id="mb" viewBox="0 0 600 900" style="left:266px;top:650px;width:548px;height:822px">{MB}</svg><div class="fl"></div>
<div class="a" id="lo"><div>{LOGO}</div>MoveSafe</div><div class="a" id="bt"><span id="b1">S'abonner</span><span id="b2">Abonné ✓</span></div><div class="a" id="so2">Source : décret n° 2016-382<br>du 30 mars 2016</div><div class="a" id="tampon">BON ÉTAT</div><div class="a" id="cur" style="left:0;top:0"><svg viewBox="0 0 40 52" width="56" height="72"><path d="M4 3 L4 42 L14 32 L21 48 L28 45 L21 29 L35 29 Z" fill="#13141A" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg></div><div class="a" id="tuile"></div></div>
<div class="clip" id="accw" data-start="0" data-duration="3.3" data-track-index="6" style="position:absolute;inset:0"><div id="acc">Quand votre collègue<br>écrit <b>« Bon état »</b></div></div>
{"".join(ch)}<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="27" data-track-index="20" data-volume="1"></audio></div>
<script>const E={json.dumps(env,separators=(",",":"))};
const tl=gsap.timeline({{paused:true}}),$=(s)=>document.querySelector(s),A=(s)=>[...document.querySelectorAll(s)],cl=(x)=>Math.min(1,Math.max(0,x)),e=(n)=>gsap.parseEase(n);
const K=[[0,0,540,1,40,.13],[4.3,4.92,2540,1.02,10,.12,"power4.inOut"],[6.3,6.62,540,1.16,10,.05,"power4.inOut"],[7.72,8.05,2540,1.1,0,.04,"power4.inOut"],[8.62,9.25,2930,.735,12,.05,"power3.inOut"],[11.5,11.86,540,1.22,0,.1,"power4.inOut"],[13.05,13.5,897,4.8,0,0,"power2.in"]];
const cam=(t)=>{{let s=[540,1];for(let i=0;i<K.length;i++){{const k=K[i],n=K[i+1]?K[i+1][0]:13.8;if(t<k[0])break;if(t<k[1]){{const p=e(k[6])((t-k[0])/(k[1]-k[0]));return[s[0]+(k[2]-s[0])*p,s[1]+(k[3]-s[1])*p-.12*Math.sin(Math.PI*p)];}}const h=(t-k[1])/(n-k[1]);s=[k[2]+k[4]*h,k[3]*(1+k[5]*h)];}}return s;}};
/* t : [début, durée, valeur] : interpolation simple entre états */
const D=[[13.3,13.3,540,700,.96,.03],[15.75,16.1,400,660,1.16,.04],[16.55,16.95,735,690,1.12,.04],[18.1,18.45,735,740,1.36,.08],[20.35,20.72,735,740,1.36,0]];
const dc=(t)=>{{let s=[540,700,.96];for(let i=0;i<D.length;i++){{const k=D[i],n=D[i+1]?D[i+1][0]:20.8;if(t<k[0])break;const p=k[1]>k[0]?e("power4.inOut")(cl((t-k[0])/(k[1]-k[0]))):1;if(t<k[1])return s.map((v,j)=>v+(k[2+j]-v)*p);s=[k[2],k[3],k[4]*(1+k[5]*cl((t-k[1])/(n-k[1])))];}}return s;}};
const step=(L,t)=>{{let v=L[0][2];for(const[a,d,x]of L){{if(t<a)break;v=v+(x-v)*e("power2.inOut")(cl((t-a)/(d||1e-6)));}}return v;}};
const BL={{so:[1.2,3.1,7.6],ma:[5.0,6.15,8.35,10.4],mb:[21.3,22.9,24.35,26.45]}};
const LID={{so:[[0,0,0],[6.6,.15,-13],[7.7,.2,0],[12.05,.35,40]],ma:[[0,0,0],[8.4,.2,-6],[9.3,.3,0]],mb:[[0,0,0],[24.3,.25,-6],[26.35,.3,36]]}};
const LK={{so:[[0,0,0],[6.7,.2,-6]],ma:[[0,0,0],[8.42,.16,13],[9.35,.2,0],[10.3,.18,12],[10.85,.18,0]],mb:[[0,0,0],[23.5,.2,8],[24.45,.25,-12],[25.0,.2,0]]}};
const BR={{so:[[0,0,0],[6.62,.15,-20],[8,.2,0],[12,.3,6]],ma:[[0,0,0],[8.45,.18,-12],[9.4,.2,0],[10.92,.15,-9]],mb:[[0,0,0],[23.5,.15,-8],[24.1,.2,0],[24.45,.2,-12],[25.1,.2,0],[25.95,.15,-10]]}};
const TI={{so:[[0,0,-2],[1.4,.4,2],[2.9,.4,-3],[6.62,.18,5],[12,.4,-7]],ma:[[0,0,0],[8.42,.22,6],[9.4,.3,-1],[10.9,.18,3]],mb:[[0,0,2],[21.6,.4,-3],[22.6,.4,2],[23.5,.2,4],[24.45,.25,-4],[25.6,.2,3]]}};
const master=()=>{{const t=tl.time(),c=cam(t);$("#cam").style.transform=`translate(540px,700px) rotate(${{.6*Math.sin(t*.9)}}deg) scale(${{c[1]}}) translate(${{-c[0]-8*Math.sin(t*1.1)}}px,${{-700+250*e("power2.in")(cl((t-13.05)/.45))-7*Math.cos(t*1.3)}}px)`;
 for(const[id,n,cx,cy]of[["so","sophie",300,540],["ma","marc",300,540],["mb","marc",300,540]]){{const v=E[n][Math.min(E[n].length-1,Math.floor(t*30))],q="#"+id+" ";
  $(q+".tete").setAttribute("transform",`translate(0 ${{(-5*v+3*Math.sin(t*1.7)).toFixed(2)}}) rotate(${{step(TI[id],t).toFixed(2)}} ${{cx}} ${{cy}})`);
  const p=$(q+".parle");p.setAttribute("ry",(4+24*v).toFixed(1));p.setAttribute("rx",(36-9*v).toFixed(1));p.style.opacity=v>.08?1:0;$(q+".bouche").style.opacity=v>.08?0:1;
  let b=0;for(const x of BL[id])b=Math.max(b,1-Math.abs(t-x)/.09);A(q+".paupieres").forEach(g=>g.setAttribute("transform",`translate(0 ${{(step(LID[id],t)+42*cl(b)).toFixed(1)}})`));
  A(q+".regard").forEach(g=>g.setAttribute("transform",`translate(${{step(LK[id],t).toFixed(1)}} 0)`));
  const S=A(q+".sourcils path");S[1].setAttribute("transform",`translate(0 ${{step(BR[id],t).toFixed(1)}})`);S[0].setAttribute("transform",`translate(0 ${{(step(BR[id],t)*.3).toFixed(1)}})`);}}
 const sw=9*Math.sin(t*7)*Math.exp(-Math.max(0,t-4.9)*1.1)*(t>4.4?1:0)+7*Math.sin((t-8)*8)*Math.exp(-Math.max(0,t-8)*1.4)*(t>8?1:0)+1.5*Math.sin(t*2);$("#ma .trousseau").setAttribute("transform",`translate(-24 0) rotate(${{sw.toFixed(2)}} 452 566)`);
 $("#mb .trousseau").setAttribute("transform",`translate(-24 0) rotate(${{(10*Math.sin((t-20.9)*7)*Math.exp(-Math.max(0,t-20.9)*.9)+7*Math.sin((t-25.95)*8)*Math.exp(-Math.max(0,t-25.95)*1.4)*(t>25.95?1:0)).toFixed(2)}} 452 566)`);
 $("#dcam").style.transform=`translate(540px,700px) scale(${{dc(t)[2]}}) rotate(${{.5*Math.sin(t*.9)}}deg) translate(${{-dc(t)[0]-6*Math.sin(t*1.1)}}px,${{-dc(t)[1]-6*Math.cos(t*1.3)}}px)`;
 $("#amp").setAttribute("transform",`rotate(${{(2.4*Math.sin(t*1.5)).toFixed(2)}} 2700 -500)`);
 const m=(t>4.6&&t<6.46)||(t>7.88&&t<11.68);$("#qui").textContent=m?"Marc, sur place":"Sophie, au bureau";
 const y2=Math.max(1-Math.abs(t-20.1)/.08,0);A(".yx2").forEach(g=>g.setAttribute("transform",`translate(0 ${{654*cl(y2)*.95}}) scale(1 ${{1-.95*cl(y2)}})`));
 const y=Math.max(1-Math.abs(t-10.05)/.08,1-Math.abs(t-11.3)/.08);$("#yx").setAttribute("transform",`translate(0 ${{654*cl(y)*.95}}) scale(1 ${{1-.95*cl(y)}})`);}};
tl.fromTo("#onde path",{{strokeDasharray:1700,strokeDashoffset:1700}},{{strokeDashoffset:0,duration:.5,ease:"power3.in"}},4.12);tl.to("#onde",{{opacity:0,duration:.2}},4.9);
tl.fromTo("#cer",{{strokeDasharray:1800,strokeDashoffset:1800}},{{strokeDashoffset:0,duration:.5,ease:"power2.inOut"}},10.88);
tl.fromTo("#chat",{{y:190}},{{y:0,duration:.35,ease:"back.out(1.6)"}},9.75);
/* accroche : lisible dès la première image */
tl.fromTo("#acc",{{scale:1.05,rotation:-1.5}},{{scale:1,rotation:-.5,duration:.35,ease:"back.out(2.5)"}},0);tl.to("#acc",{{scale:1.03,rotation:.6,duration:2.6,ease:"none"}},.35);
tl.fromTo("#acc b",{{scale:1}},{{scale:1.09,duration:.16,yoyo:true,repeat:1,ease:"power2.out"}},.9);
tl.to("#acc",{{y:-760,rotation:-7,duration:.32,ease:"power3.in"}},2.95);
tl.fromTo(".chip",{{opacity:0}},{{opacity:1,duration:.25}},3.2);
/* ===== jour ===== */
const IN=(s,t,f,d=.4,z="back.out(1.5)")=>tl.fromTo(s,f,{{opacity:1,x:0,y:0,scale:1,rotation:0,duration:d,ease:z}},t);
tl.fromTo("#aube",{{opacity:0}},{{opacity:1,duration:.35}},12.95);
tl.fromTo("#jour",{{clipPath:"circle(0px at 700px 660px)"}},{{clipPath:"circle(1600px at 700px 660px)",duration:.2,ease:"power1.in"}},13.42);
tl.fromTo("#ray",{{x:-300}},{{x:900,duration:7.4,ease:"none"}},13.3);
tl.fromTo("#tel",{{y:1300,rotation:12}},{{y:0,rotation:0,duration:.6,ease:"power4.out"}},13.42);
[13.66,13.92,14.18,14.44].forEach((t,i)=>IN("#l"+i,t,{{opacity:0,x:120}},.32));
[15.04,15.18,15.3,15.42].forEach((t,i)=>IN("#e"+i,t,{{opacity:0,scale:2.2}},.24,"power4.in"));
IN("#vis",15.78,{{opacity:0,scale:1.3,transformOrigin:"262px 640px"}},.26);tl.to("#vis",{{opacity:0,duration:.1}},16.24);
tl.fromTo("#flash",{{opacity:0}},{{opacity:.95,duration:.05}},16.2);tl.to("#flash",{{opacity:0,duration:.3}},16.26);
tl.fromTo("#ph0",{{opacity:0,scale:1.15,rotation:0}},{{opacity:1,scale:1,rotation:-5,duration:.25,ease:"power3.out"}},16.22);
tl.to("#ph0",{{x:352,y:62,scale:.52,rotation:0,duration:.5,ease:"power3.inOut"}},16.72);tl.to("#ph0",{{opacity:0,duration:.1}},17.2);
tl.to(["#l1","#l2","#l3"],{{opacity:0,y:160,duration:.3,ease:"power2.in",stagger:.05}},16.8);
IN("#v0",17.16,{{opacity:0}},.1);IN("#v1",17.5,{{opacity:0,x:260,rotation:14}},.42);
IN("#ident",18.35,{{opacity:0,scale:.6}},.35,"back.out(2.2)");
tl.fromTo(".chat2",{{y:210}},{{y:0,duration:.35,ease:"back.out(1.6)",stagger:.18}},19.5);
tl.fromTo("#icz",{{opacity:0,scale:1}},{{opacity:1,duration:.05}},20.36);tl.to("#icz",{{scale:60,duration:.36,ease:"power3.in"}},20.38);
/* ===== fin ===== */
tl.fromTo("#tuile",{{clipPath:"inset(0px 0px 0px 0px round 0px)"}},{{clipPath:"inset(300px 744px 1490px 206px round 30px)",duration:.5,ease:"expo.out"}},20.74);tl.to("#tuile",{{opacity:0,duration:.1}},21.2);
IN("#lo",21.05,{{opacity:0}},.12,"none");IN("#bt",21.5,{{opacity:0,y:50,scale:.9}});IN("#so2",22.0,{{opacity:0,y:20}});
tl.fromTo("#mb",{{y:700}},{{y:0,duration:.55,ease:"back.out(1.3)"}},20.85);
tl.set("#b2",{{opacity:0}},0);tl.fromTo("#cur",{{x:1120,y:1000}},{{x:700,y:540,duration:.65,ease:"power3.out"}},22.75);
tl.to(["#cur","#bt"],{{scale:.93,duration:.08}},23.62);tl.to(["#cur","#bt"],{{scale:1,duration:.28,ease:"back.out(2)"}},23.72);
tl.to("#b1",{{opacity:0,y:-20,duration:.15}},23.72);tl.fromTo("#b2",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,immediateRender:false}},23.8);tl.to("#bt",{{backgroundColor:"#13141A",duration:.3}},23.74);
tl.to("#cur",{{x:1000,y:900,opacity:0,duration:.6,ease:"power2.in"}},24.2);
tl.fromTo("#tampon",{{opacity:0,scale:3,rotation:-26}},{{opacity:1,scale:1,rotation:-9,duration:.22,ease:"power4.in"}},25.78);
tl.fromTo("#fin",{{y:0}},{{y:9,duration:.05,yoyo:true,repeat:3}},26.0);
{chr(10).join(js)}
tl.to({{k:0}},{{k:1,duration:{T},ease:"none",onUpdate:master}},0);window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);master();</script></body></html>'''
(H/'index.html').write_text(html,encoding='utf-8')
