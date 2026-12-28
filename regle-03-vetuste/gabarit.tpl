<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{font-family:"Inter Display";font-weight:900;src:url("assets/fonts/InterDisplay-Black.otf")}
@font-face{font-family:"Fraunces";font-weight:600;src:url("assets/fonts/fraunces-latin-600-normal.woff2")}
@font-face{font-family:"Fraunces";font-weight:700;src:url("assets/fonts/fraunces-latin-700-normal.woff2")}
:root{--coral:#FF6B47;--coral-d:#BF3E22;--ink:#13141A;--green:#2E9E62}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#17151A}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;color:var(--ink)}
.layer{position:absolute;inset:0;overflow:hidden}.abs{position:absolute}
.mono{font-family:"DejaVu Sans Mono",monospace}.disp{font-family:"Inter Display",Inter,sans-serif;font-weight:900}
#stage{position:absolute;inset:0;perspective:1900px;perspective-origin:540px 755px}
#world{position:absolute;left:0;top:0;width:0;height:0;transform-origin:0 0}
#night{position:absolute;left:-3200px;top:-1800px;width:6400px;height:6600px;background:url(assets/bois-nuit.jpg)}
#dayw{position:absolute;left:-3300px;top:1200px;width:3200px;height:3200px;background:url(assets/bois-jour.jpg)}
.pane{position:absolute;background:rgba(255,250,235,.34);transform:skewX(-24deg)}
.obj{position:absolute;filter:drop-shadow(0 26px 24px rgba(0,0,0,.45))}
/* A moquette */
#rug{left:-450px;top:-190px;width:980px;height:760px;transform:rotate(-4deg)}
#rug img{position:absolute;inset:0;width:100%;height:100%}
#hook{left:-440px;top:-335px;transform:rotate(-3deg)}
#hook .h1{color:#fff;font-weight:600;font-size:56px;margin:0 0 14px 14px;text-shadow:0 4px 18px rgba(0,0,0,.7)}
#hook .h2{background:var(--coral);color:#fff;font-size:150px;line-height:1.02;letter-spacing:-.03em;padding:6px 32px 20px;border-radius:10px;box-shadow:0 24px 50px rgba(0,0,0,.45)}
#mug{left:222px;top:40px;width:290px;height:290px}
/* B devis */
.paper{background:#FBF9F4;border-radius:6px;box-shadow:0 30px 60px rgba(0,0,0,.42),0 2px 0 rgba(255,255,255,.6) inset}
#quote{left:880px;top:-190px;width:740px;height:640px;padding:48px 52px;transform:rotate(2deg)}
.kick{font-size:31px;color:#676B75;display:flex;justify-content:space-between}
.ttl{font-family:Fraunces,serif;font-weight:700;font-size:76px;letter-spacing:-.02em;margin-top:10px}
.ln{display:flex;justify-content:space-between;font-size:36px;font-weight:600;border-top:2px solid #E3DED3;padding:22px 0}
#qtot{display:flex;justify-content:space-between;align-items:center;margin-top:8px;background:#F0ECE2;border-radius:14px;padding:16px 26px;font-size:36px;font-weight:700}
#qtot b{font-size:92px;letter-spacing:-.03em}
#strike,#tline{position:absolute;left:0;top:0;overflow:visible}
/* C frise */
.yr{position:absolute;width:260px;height:200px;border-radius:14px;overflow:hidden;box-shadow:0 22px 44px rgba(0,0,0,.45)}
.yrp{position:absolute;inset:0;background:url(assets/moquette-neuve.png) -80px -80px/900px}
.yrp.old{background:url(assets/moquette-usee.png) -20px -300px/900px;filter:brightness(.74) sepia(.4)}
.yr span{position:absolute;left:14px;bottom:14px;background:#fff;border-radius:10px;padding:6px 16px;font-weight:800;font-size:34px}
#note{left:890px;top:2110px;width:720px;height:400px;padding:46px 52px;transform:rotate(-2deg)}
#note .big{font-family:Fraunces,serif;font-weight:700;font-size:142px;letter-spacing:-.03em;line-height:1}
#note p{font-size:42px;font-weight:600;line-height:1.3;margin-top:46px;color:#454853}
#note .src{font-size:28px;color:var(--coral-d);margin-top:20px}
/* D grille + calculatrice */
#grid{left:-600px;top:2010px;width:800px;height:590px;padding:46px 52px;transform:rotate(-2deg)}
#grid .tag{background:var(--ink);color:#fff;border-radius:10px;padding:6px 18px;font-size:31px;font-weight:700}
.gr{position:relative;display:flex;justify-content:space-between;align-items:center;height:112px;border-top:2px solid #E3DED3;font-size:40px;font-weight:600}
.gr b{font-size:46px;font-weight:800}
#grhl{position:absolute;inset:8px -20px;border:5px solid var(--coral);border-radius:18px;background:rgba(255,107,71,.1)}
#calc{left:-500px;top:2860px;width:600px;height:660px;border-radius:44px;background:linear-gradient(170deg,#3A3C47,#23242C);padding:34px;box-shadow:0 40px 70px rgba(0,0,0,.55),inset 0 3px 0 rgba(255,255,255,.14)}
#slot{position:absolute;left:66px;right:66px;top:-9px;height:18px;border-radius:9px;background:#0C0D10;box-shadow:0 2px 0 rgba(255,255,255,.12)}
#lcd{height:138px;border-radius:20px;background:#C9D6C2;box-shadow:inset 0 6px 14px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:flex-end;padding:0 30px;font-weight:700;font-size:96px;color:#1C241B;letter-spacing:-.02em}
#keys{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:28px}
#keys i{font-style:normal;height:88px;border-radius:20px;background:#4B4E5B;color:#fff;font-weight:700;font-size:42px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 0 #1A1B21}
#keys .kc{background:var(--coral);box-shadow:0 6px 0 #A33A1E}
#rwrap{left:-420px;top:2200px;width:440px;height:660px;overflow:hidden}
#rcp{position:absolute;left:0;top:0;width:440px;height:660px;background:#FFFEFA;padding:26px 30px 0;font-size:33px}
.rl{display:flex;justify-content:space-between;height:58px;align-items:center;font-weight:600;color:#454853}
.rh{height:74px;border-bottom:3px dashed #CFC9BC;color:var(--ink);font-weight:800;margin-bottom:8px}
.rt{display:flex;justify-content:space-between;align-items:center;margin:14px -12px 0;background:var(--coral);color:#fff;border-radius:14px;padding:10px 18px;font-weight:800;font-size:36px}
.rt b{font-size:84px;letter-spacing:-.03em}
/* E photos + téléphone */
.pola{position:absolute;width:390px;height:470px;background:#fff;border-radius:8px;padding:24px;box-shadow:0 30px 60px rgba(0,0,0,.42)}
.pola .ph{position:relative;width:342px;height:342px;overflow:hidden;background:#B9BBC2}
.pola .cp{font-weight:800;font-size:44px;text-align:center;margin-top:16px}
.phn{position:absolute;inset:0;background:url(assets/moquette-neuve.png) -90px -60px/760px}
.pht{position:absolute;inset:0;background:url(assets/moquette-tachee.png) -290px -70px/760px}
#pe{left:-2110px;top:2470px}#ps{left:-1690px;top:2540px}
#pq{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:250px;color:var(--coral);background:#2A2B33}
#phone{left:-1930px;top:2270px;width:460px;height:850px;border-radius:70px;background:#16171C;padding:15px;box-shadow:0 60px 90px rgba(80,55,25,.45),inset 0 0 0 2px #2A2B33}
#scr{position:relative;width:100%;height:100%;border-radius:56px;background:#F6F4F0;overflow:hidden}
#notch{position:absolute;left:50%;top:13px;width:116px;height:30px;margin-left:-58px;border-radius:15px;background:#16171C}
#apph{position:absolute;left:26px;top:62px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:38px}
#appic{width:62px;height:62px}
#cmp{position:absolute;left:20px;top:146px;width:390px;height:330px;border-radius:26px;overflow:hidden}
#cmp .phn{background-size:860px}#cmp .pht{background-size:860px;background-position:-330px -90px}
#cmpt{position:absolute;inset:0}
#bar{position:absolute;top:0;bottom:0;left:0;width:8px;margin-left:-4px;background:#fff;box-shadow:0 0 14px rgba(0,0,0,.35)}
#bar::after{content:"";position:absolute;left:-22px;top:50%;width:52px;height:52px;margin-top:-26px;border-radius:50%;background:#fff;box-shadow:0 6px 16px rgba(0,0,0,.3)}
.lb{position:absolute;bottom:14px;background:rgba(19,20,26,.85);color:#fff;border-radius:10px;padding:5px 14px;font-weight:700;font-size:28px}
.er{position:absolute;left:20px;right:20px;height:92px;background:#fff;border-radius:22px;display:flex;align-items:center;justify-content:space-between;padding:0 20px;font-weight:700;font-size:32px;box-shadow:0 8px 20px rgba(19,20,26,.08)}
.er b{font-size:28px;padding:7px 14px;border-radius:12px}
.ok{background:#E3F3EA;color:#1F7A49}.ko{background:#FFE9E3;color:var(--coral-d)}
#iczoom{left:-1889px;top:2347px;width:62px;height:62px;border-radius:14px;background:linear-gradient(135deg,#FF8A2A,#FF4A22)}
/* lumière */
#lamp{background:radial-gradient(circle 1050px at 50% 38%,rgba(255,176,116,.20),rgba(255,150,90,.05) 45%,rgba(6,6,10,.60) 82%,rgba(4,4,8,.82) 100%)}
#headn{background:linear-gradient(180deg,rgba(10,9,13,.97) 0,rgba(10,9,13,.93) 18.5%,rgba(10,9,13,0) 23.5%)}
#footn{background:linear-gradient(180deg,rgba(10,9,13,0) 52%,rgba(10,9,13,.9) 60%,rgba(8,8,11,.96) 100%)}
#footl{background:linear-gradient(180deg,rgba(250,244,232,0) 54%,rgba(250,244,232,.90) 62%,rgba(247,239,224,.95) 100%)}
#grain{position:absolute;inset:0;z-index:50;opacity:.05;mix-blend-mode:overlay}
/* sous-titres, puces */
.cap{position:absolute;left:110px;width:860px;top:1150px;text-align:center;font-weight:600;font-size:48px;line-height:1.32;letter-spacing:-.01em;z-index:40}
.cap.d{color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.5)}.cap.l{color:var(--ink)}
.cw{display:inline-block;position:relative}.hl{padding:0 10px;margin:0 -2px}
.hlbg{position:absolute;left:0;right:0;top:4px;bottom:2px;background:var(--coral);transform-origin:0 50%;border-radius:4px}.hlt{position:relative;color:#fff;text-shadow:none}
.chip{position:absolute;top:300px;height:64px;padding:0 26px;border-radius:32px;display:flex;align-items:center;gap:14px;background:rgba(32,33,41,.88);border:1.5px solid rgba(255,255,255,.1);color:#E9E9EE;font-size:30px}
.chip .dot{width:16px;height:16px;border-radius:50%;background:var(--coral);box-shadow:0 0 14px var(--coral)}
/* fin (identique au gabarit A) */
#s6room{inset:-60px;background:url(assets/bois-jour.jpg);filter:blur(14px)}
#s6bg{position:absolute;inset:0;background:rgba(246,244,240,.84)}
#tile{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(135deg,#FF8A2A,#FF4A22);z-index:5}
#logo{left:168px;top:470px;display:flex;align-items:center;gap:30px}
#logoic{width:150px;height:150px;filter:drop-shadow(0 16px 30px rgba(255,90,40,.35))}
#wm{font-weight:800;font-size:124px;letter-spacing:-.035em}
#btn{left:240px;top:720px;width:600px;height:120px;border-radius:30px;background:var(--coral);color:#fff;font-weight:700;font-size:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 24px 50px rgba(255,107,71,.35),0 0 0 10px rgba(255,107,71,.12)}
#btnt2{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
#url{left:0;width:1080px;top:880px;text-align:center;font-size:30px;color:#676B75}
#src{left:0;width:1080px;top:1010px;text-align:center;font-size:28px;line-height:1.35;color:#676B75}
#cursor{left:0;top:0;z-index:12}#ripple{left:780px;top:800px;width:40px;height:40px;border-radius:50%;border:4px solid #fff}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="@@TOTAL@@" data-width="1080" data-height="1920" data-motion-blur="on">
<div id="desk" class="layer clip" data-start="0" data-duration="21.1" data-track-index="0" style="z-index:1">
 <div id="stage"><div id="world">
  <div id="night"></div>
  <div id="dayw">
   <div class="pane" style="left:900px;top:300px;width:330px;height:2200px"></div><div class="pane" style="left:1280px;top:300px;width:330px;height:2200px"></div><div class="pane" style="left:1900px;top:300px;width:330px;height:2200px"></div>
  </div>
  <!-- A -->
  <div class="obj" id="rug"><img src="assets/moquette-usee.png" alt=""/><img id="stain" src="assets/moquette-tachee.png" alt=""/></div>
  <svg class="obj" id="mug" viewBox="0 0 290 290"><defs><radialGradient id="cf" cx=".4" cy=".35"><stop offset="0" stop-color="#6B4027"/><stop offset="1" stop-color="#2E190D"/></radialGradient><linearGradient id="mg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#C9C4BA"/></linearGradient></defs>
   <rect x="205" y="112" width="84" height="54" rx="27" fill="none" stroke="url(#mg)" stroke-width="20"/><circle cx="125" cy="140" r="112" fill="url(#mg)"/><circle cx="125" cy="140" r="93" fill="url(#cf)"/><path d="M60 110 Q85 62 140 62" stroke="rgba(255,255,255,.28)" stroke-width="9" fill="none" stroke-linecap="round"/></svg>
  <div class="abs" id="hook"><div class="h1">Propriétaire :</div><div class="h2 disp">6 ans de<br>moquette.</div></div>
  <!-- B -->
  <div class="abs paper" id="quote"><div class="kick mono"><span>Séjour</span><span>exemple</span></div><div class="ttl">Devis moquette</div>
   <div class="ln" style="margin-top:30px"><span>Fourniture</span><span>incluse</span></div><div class="ln"><span>Pose</span><span>incluse</span></div>
   <div id="qtot"><span>Prix du neuf</span><b class="disp">1 000 €</b></div></div>
  <!-- C -->
  <svg id="tline" width="10" height="10"><line id="tl1" x1="1250" y1="430" x2="1250" y2="430" stroke="#FF6B47" stroke-width="10" stroke-linecap="round"/></svg>
  @@CHIPS@@
  <div class="abs paper" id="note"><div class="big" id="vet">Vétusté</div><p id="vdef">L'usure due au temps<br>ou à l'usage normal.</p></div>
  <!-- D -->
  <div class="abs paper" id="grid"><div class="kick mono"><span>Annexée au bail</span><span class="tag">Exemple</span></div><div class="ttl" style="margin-bottom:26px">Grille de vétusté</div>
   <div class="gr"><span>Élément</span><b id="g1">Moquette</b></div><div class="gr"><span>Durée de vie</span><b id="g2">10 ans</b></div><div class="gr"><div id="grhl"></div><span>Abattement</span><b id="g3" style="position:relative;color:#BF3E22">−10 % par an</b></div></div>
  <div class="abs" id="rwrap"><div id="rcp" class="mono">@@RECEIPT@@</div></div>
  <div class="abs" id="calc"><div id="slot"></div><div id="lcd" class="mono">0</div><div id="keys">@@KEYS@@</div></div>
  <!-- E -->
  <div class="abs" id="phone"><div id="scr"><div id="notch"></div><div id="apph"><div id="appic">@@LOGO@@</div>Séjour</div>
   <div id="cmp"><div class="phn"></div><div id="cmpt"><div class="pht"></div></div><div id="bar"></div><div class="lb" style="left:14px">Entrée</div><div class="lb" style="right:14px">Sortie</div></div>
   <div class="er" id="er0" style="top:498px"><span>Moquette</span><b class="ko">Tache</b></div><div class="er" id="er1" style="top:606px"><span>Murs</span><b class="ok">Identique</b></div><div class="er" id="er2" style="top:714px"><span>Fenêtre</span><b class="ok">Identique</b></div>
   </div></div>
  <div class="pola" id="pe"><div class="ph"><div class="phn"></div><div id="pq" class="disp">?</div></div><div class="cp">Entrée</div></div>
  <div class="pola" id="ps"><div class="ph"><div class="pht"></div></div><div class="cp">Sortie</div></div>
  <div class="abs" id="iczoom"></div>
  <!-- crayon : pointe en 0,0 -->
  <svg id="strike" width="10" height="10"><path id="stp" d="M1180 318 C 1270 286 1340 322 1430 292 S 1530 288 1590 262" fill="none" stroke="#E0452A" stroke-width="16" stroke-linecap="round"/><path id="und" d="M945 2322 C 1060 2300 1200 2336 1440 2304" fill="none" stroke="#E0452A" stroke-width="13" stroke-linecap="round"/></svg>
  <div class="abs" id="pen" style="left:0;top:0;width:0;height:0"><svg width="560" height="60" viewBox="0 0 560 60" style="position:absolute;left:0;top:-30px;overflow:visible;transform-origin:0 30px;transform:rotate(-52deg);filter:drop-shadow(14px 26px 14px rgba(0,0,0,.45))">
   <path d="M0 30 L66 8 L66 52Z" fill="#E9C9A0"/><path d="M0 30 L22 22.5 L22 37.5Z" fill="#C23A20"/><rect x="66" y="8" width="410" height="15" fill="#FF8A66"/><rect x="66" y="23" width="410" height="15" fill="#FF6B47"/><rect x="66" y="38" width="410" height="14" fill="#C94A2C"/><rect x="476" y="8" width="34" height="44" fill="#C5C8CF"/><rect x="510" y="8" width="42" height="44" rx="10" fill="#F3EFE6"/></svg></div>
 </div></div>
 <div class="abs layer" id="lamp"></div><div class="abs layer" id="headn"></div><div class="abs layer" id="footn"></div><div class="abs layer" id="footl"></div>
</div>
<div id="chips" class="layer clip" data-start="0" data-duration="16.9" data-track-index="5" style="z-index:30">
 <div class="chip mono" id="chipL" style="left:110px"><b id="cl">6 ans</b></div><div class="chip mono" id="chipR" style="right:110px"><span class="dot"></span>Règle #3</div></div>
<div id="s6" class="layer clip" data-start="20.98" data-duration="4.42" data-track-index="4" style="z-index:6">
 <div class="abs" id="s6room"></div><div id="s6bg"></div>
 <div class="abs" id="s6cam" style="inset:0"><div class="abs" id="logo"><div id="logoic">@@LOGO@@</div><div id="wm">MoveSafe</div></div>
  <div class="abs" id="btn"><span id="btnt1">S'abonner</span><span id="btnt2">Abonné ✓</span></div><div class="abs mono" id="url">movesafe-app.com</div>
  <div class="abs" id="src">Sources : loi du 6 juillet 1989, art. 7<br>Décret n° 2016-382 du 30 mars 2016</div><div class="abs" id="ripple"></div><div class="abs" id="cursor">@@CURSOR@@</div></div>
 <div class="abs" id="tile"></div></div>
@@CAP_HTML@@
<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="@@OFF@@" data-duration="23.5" data-track-index="20" data-volume="1"></audio>
<svg id="grain" viewBox="0 0 1080 1920" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1 0"/></filter><rect width="1080" height="1920" filter="url(#gn)"/></svg>
</div>
<script>
const tl=gsap.timeline({paused:true}),$=(i)=>document.getElementById(i);
const IN=(s,t,f,d=.45,e="expo.out")=>tl.fromTo(s,f,{opacity:1,x:0,y:0,scale:1,filter:"blur(0px)",duration:d,ease:e},t);
/* ===== CAMÉRA : [début, fin, x, y, zoom, rotation, bascule, dérive pendant la pose (dx,dy,dz), ease] ===== */
const K=[[0,0,14,-22,1.0,-2,15,14,-14,.055],
 [3.45,4.05,1250,120,1.0,2,7,10,60,.06,"power3.inOut"],
 [5.62,7.75,1250,2020,.98,-1.5,9,0,0,0,"sine.inOut"],
 [7.75,8.2,1250,2330,1.04,1,5,-30,10,.05,"power2.out"],
 [8.95,9.6,-200,2300,1.0,-2,7,-10,40,.07,"power3.inOut"],
 [12.5,13.1,-200,2790,.93,1.5,8,0,-60,.05,"power3.inOut"],
 [14.85,15.45,-1700,2745,.97,-2.5,6,20,-10,.07,"power3.inOut"],
 [17.1,17.8,-1700,2745,1.0,1.5,5,0,0,.05,"power2.inOut"],
 [20.45,20.98,-1858,2378,7,0,0,0,0,0,"power3.in"]];
const camAt=(t)=>{let s=K[0].slice(2,7);
 for(let i=0;i<K.length;i++){const k=K[i],to=k.slice(2,7),n=K[i+1]?K[i+1][0]:99;
  if(t<k[0])break;
  if(t<k[1]){const p=gsap.parseEase(k[10])((t-k[0])/(k[1]-k[0]));return s.map((v,j)=>j===2?v*Math.pow(to[2]/v,p):v+(to[j]-v)*p);}
  const h=Math.min(1,(t-k[1])/(n-k[1]));s=[to[0]+k[7]*h,to[1]+k[8]*h,to[2]*(1+k[9]*h),to[3]*(1-.6*h),to[4]];}
 return s;};
const tipY=(t)=>{const p=gsap.parseEase("sine.inOut")(Math.min(1,Math.max(0,(t-5.62)/2.13)));return 430+p*1690;};
const back=gsap.parseEase("back.out(1.7)"),cl=(x)=>Math.min(1,Math.max(0,x));
const STEPS=[13.12,13.4,13.54,13.68,13.82,13.96,14.1,14.32];
const master=()=>{const t=tl.time(),c=camAt(t),q=Math.min(1,(21-t)/.5<0?0:(21-t)/.5);
 const x=c[0]+10*Math.sin(t*1.1)*q,y=c[1]+9*Math.cos(t*.9)*q,r=c[3]+.5*Math.sin(t*.8)*q;
 $("world").style.transform=`translate(540px,755px) rotateX(${c[4]}deg) rotate(${r}deg) scale(${c[2]}) translate(${-x}px,${-y}px)`;
 const ty=tipY(t);$("tl1").setAttribute("y2",ty);$("tl1").style.opacity=t>5.62?1:0;
 for(let i=0;i<6;i++){const p=cl((ty-(600+i*240))/190);$("yr"+i).style.transform=`rotate(${(i%2?3:-3)*p}deg) scale(${p<=0?0:back(p)})`;}
 let n=0;STEPS.forEach(s=>{if(t>=s)n++;});
 $("lcd").textContent=n===0?(t>12.95?"1 000":"0"):n===1?"1 000":String(1000-100*Math.min(6,n-1));
 $("cl").textContent=t<5.62?"6 ans":t<8.95?"An "+Math.max(1,Math.min(6,Math.floor((ty-600)/240)+1))+" / 6":t<13.3?"−10 % / an":"−"+Math.min(60,10*Math.max(0,n-1))+" %";};
/* ===== A ===== */
IN("#chipL",.1,{opacity:0,y:-20},.4);IN("#chipR",.3,{opacity:0,y:-20},.4);
tl.fromTo("#mug",{x:0,y:0,rotation:0},{x:-34,y:16,rotation:-16,duration:.16,ease:"power3.out"},2.88);
tl.to("#mug",{x:60,y:40,rotation:12,duration:.5,ease:"back.out(1.6)"},3.04);
tl.fromTo("#mug",{scale:1},{scale:1.04,duration:1.2,ease:"sine.inOut",yoyo:true,repeat:1},.3);
tl.fromTo("#stain",{clipPath:"circle(0px at 640px 340px)"},{clipPath:"circle(420px at 640px 340px)",duration:.6,ease:"power3.out"},2.98);
tl.fromTo("#hook .h2",{scale:1},{scale:1.035,duration:.18,ease:"power2.out",yoyo:true,repeat:1,transformOrigin:"0% 50%"},2.2);
/* ===== B ===== */
tl.fromTo("#quote",{x:260,y:-760,rotation:16},{x:0,y:0,rotation:2,duration:.62,ease:"power4.out"},3.5);
IN("#quote .ln",4.1,{opacity:0,x:-30},.35);
tl.fromTo("#qtot",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.3,ease:"power4.out"},4.75);
tl.fromTo("#stp",{strokeDasharray:520,strokeDashoffset:520},{strokeDashoffset:0,duration:.34,ease:"power2.inOut"},5.2);
/* crayon : il guide la caméra */
const pen=[[0,.01,2100,-300,"none"],[4.45,5.15,1180,318,"power3.out"],[5.2,5.54,1590,262,"power2.inOut"],[5.54,5.62,1250,430,"power2.inOut"]];
pen.forEach((p,i)=>{if(i===0)tl.set("#pen",{x:p[2],y:p[3]},0);else tl.to("#pen",{x:p[2],y:p[3],duration:p[1]-p[0],ease:p[4]},p[0]);});
tl.to("#pen",{y:2120,duration:2.13,ease:"sine.inOut"},5.62);
tl.to("#pen",{x:945,y:2322,duration:.35,ease:"power2.inOut"},7.8);
tl.to("#pen",{x:1440,y:2304,duration:.38,ease:"power2.inOut"},8.32);
tl.to("#pen",{x:330,y:2520,duration:.68,ease:"power3.inOut"},8.9);
tl.to("#pen",{rotation:-14,duration:.34,ease:"power3.in"},8.9);tl.to("#pen",{rotation:0,duration:.4,ease:"back.out(2)"},9.24);
tl.to("#pen",{x:215,y:2490,duration:.3,ease:"power2.out"},11.7);tl.to("#pen",{x:620,y:2350,duration:.5,ease:"power3.in"},12.45);
/* ===== C ===== */
tl.fromTo("#vet",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.26,ease:"power4.out",transformOrigin:"0% 50%"},8.08);
tl.fromTo("#und",{strokeDasharray:520,strokeDashoffset:520},{strokeDashoffset:0,duration:.38,ease:"power2.inOut"},8.32);
IN("#vdef",8.2,{opacity:0,filter:"blur(8px)"},.25,"power4.out");
/* ===== D ===== */
tl.fromTo("#grid",{y:70,rotation:-7},{y:0,rotation:-2,duration:.6,ease:"power4.out"},9.1);
tl.fromTo("#g1",{opacity:0,filter:"blur(8px)"},{opacity:1,filter:"blur(0px)",duration:.2,ease:"power4.out"},10.3);
tl.fromTo("#g2",{opacity:0,filter:"blur(8px)"},{opacity:1,filter:"blur(0px)",duration:.2,ease:"power4.out"},10.95);
tl.fromTo("#g3",{opacity:0,scale:1.7},{opacity:1,scale:1,duration:.24,ease:"power4.out",transformOrigin:"100% 50%"},11.78);
tl.fromTo("#grhl",{opacity:0,scale:1.1},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},11.95);
const RY=[660,560,494,436,378,320,262,204,30];tl.set("#rcp",{y:RY[0]},0);
STEPS.forEach((s,i)=>tl.to("#rcp",{y:RY[i+1],duration:i===7?.26:.1,ease:"power2.out"},s));
[[12,13.0],[11,13.4],[11,13.54],[11,13.68],[11,13.82],[11,13.96],[11,14.1],[15,14.26]].forEach(([k,t])=>{tl.to("#key"+k,{y:5,scale:.95,duration:.05},t-.05);tl.to("#key"+k,{y:0,scale:1,duration:.07},t+.01);});
tl.fromTo("#rt",{scale:1},{scale:1.08,duration:.16,ease:"power2.out",yoyo:true,repeat:1},14.5);
/* le ticket s'arrache et part avec la caméra */
tl.to("#rwrap",{x:-1010,y:330,rotation:-14,duration:.7,ease:"power3.inOut"},14.8);
/* ===== E ===== */
tl.set(["#ps","#pe","#phone"],{opacity:0},0);tl.set(["#ps","#pe"],{opacity:1},14.98);tl.set("#phone",{opacity:1},17.05);
tl.fromTo("#ps",{x:500,y:-120,rotation:28},{x:0,y:0,rotation:5,duration:.6,ease:"power4.out"},14.98);
tl.fromTo("#pe",{x:-420,y:-300,rotation:-30},{x:0,y:0,rotation:-6,duration:.55,ease:"power4.out"},15.3);
tl.fromTo("#pq",{scale:.4,opacity:1},{scale:1,duration:.4,ease:"back.out(2.4)"},15.62);
tl.to("#pq",{scale:1.12,duration:.3,ease:"sine.inOut",yoyo:true,repeat:1},16.05);
/* lever du soleil : balayage en biais */
tl.fromTo("#dayw",{clipPath:"polygon(0% 0%,-30% 0%,-60% 100%,0% 100%)"},{clipPath:"polygon(0% 0%,130% 0%,100% 100%,0% 100%)",duration:.7,ease:"power2.inOut"},16.6);
tl.to(["#lamp","#footn","#headn"],{opacity:0,duration:.28,ease:"power2.inOut"},16.8);tl.fromTo("#footl",{clipPath:"polygon(0% 0%,0% 0%,-60% 100%,0% 100%)"},{clipPath:"polygon(0% 0%,160% 0%,100% 100%,0% 100%)",duration:.6,ease:"power2.inOut"},16.65);
tl.to("#chips",{opacity:0,duration:.2},16.6);
tl.fromTo(".pane",{x:-120},{x:60,duration:4.4,ease:"none"},16.4);
tl.to("#rwrap",{x:-640,duration:.6,ease:"power3.inOut"},17.0);
tl.to("#pq",{opacity:0,duration:.45,ease:"power2.inOut"},16.85);
tl.fromTo("#phone",{y:1150,rotation:10},{y:0,rotation:0,duration:.7,ease:"power4.out"},17.05);
tl.to("#pe",{x:145,y:-98,rotation:0,scale:.44,duration:.42,ease:"power3.inOut"},17.62);tl.to("#ps",{x:-80,y:-168,rotation:0,scale:.44,duration:.42,ease:"power3.inOut"},17.68);
tl.to(["#pe","#ps"],{opacity:0,duration:.16},18.0);
tl.fromTo("#cmp",{opacity:0},{opacity:1,duration:.12},17.94);
const sl={v:195};const SL=()=>{$("bar").style.left=sl.v+"px";$("cmpt").style.clipPath=`inset(0px 0px 0px ${sl.v}px)`;};
tl.fromTo(sl,{v:195},{v:70,duration:.45,ease:"power2.inOut",onUpdate:SL,immediateRender:false},18.35);
tl.to(sl,{v:325,duration:.6,ease:"power2.inOut",onUpdate:SL},18.95);tl.to(sl,{v:180,duration:.5,ease:"power2.inOut",onUpdate:SL},19.7);
[19.72,20.1,20.34].forEach((t,i)=>tl.fromTo("#er"+i,{opacity:0,x:90},{opacity:1,x:0,duration:.35,ease:"back.out(1.5)"},t));
tl.to("#footl",{opacity:0,duration:.2},20.74);
tl.fromTo("#iczoom",{opacity:0,scale:1},{opacity:1,duration:.06},20.66);tl.to("#iczoom",{scale:9,borderRadius:0,duration:.28,ease:"power2.in"},20.68);
/* ===== fin ===== */
tl.fromTo("#tile",{clipPath:"inset(0px 0px 0px 0px round 0px)"},{clipPath:"inset(470px 762px 1300px 168px round 34px)",duration:.55,ease:"expo.out"},21.0);
tl.to("#tile",{opacity:0,duration:.1},21.5);tl.fromTo("#logoic",{opacity:0},{opacity:1,duration:.05},21.45);
tl.fromTo("#s6cam",{scale:1,transformOrigin:"540px 700px"},{scale:1.06,duration:4.4,ease:"power1.inOut"},21.0);
tl.fromTo("#s6room",{scale:1.2},{scale:1.08,duration:4.4,ease:"none"},21.0);
IN("#wm",21.35,{opacity:0,x:-50,filter:"blur(10px)"},.45);IN("#btn",21.75,{opacity:0,y:50,scale:.9},.45,"back.out(1.4)");IN("#url",22.05,{opacity:0,y:20},.35);IN("#src",21.95,{opacity:0},.35);
tl.set(["#ripple","#btnt2"],{opacity:0},0);
tl.fromTo("#cursor",{x:1100,y:1300},{x:760,y:790,duration:.7,ease:"power3.out"},22.35);
tl.to("#cursor",{scale:.85,duration:.08,transformOrigin:"0 0"},23.08);tl.to("#btn",{scale:.95,duration:.08},23.08);
tl.to("#cursor",{scale:1,duration:.15},23.18);tl.to("#btn",{scale:1,duration:.3,ease:"back.out(2)"},23.18);
tl.fromTo("#ripple",{opacity:1,scale:.3},{opacity:0,scale:4,duration:.6,ease:"expo.out",immediateRender:false},23.12);
tl.to("#btnt1",{opacity:0,y:-20,duration:.15},23.18);tl.fromTo("#btnt2",{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:"expo.out"},23.28);
tl.to("#btn",{backgroundColor:"#13141A",boxShadow:"0 24px 50px rgba(19,20,26,.25),0 0 0 10px rgba(19,20,26,.06)",duration:.3},23.22);
tl.to("#cursor",{x:900,y:1000,opacity:0,duration:.6,ease:"power2.in"},23.8);
@@CAP_JS@@
tl.to({k:0},{k:1,duration:@@TOTAL@@,ease:"none",onUpdate:master},0);
SL();window.__timelines["main"]=tl;tl.seek(0);master();
</script></body></html>
