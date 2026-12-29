"""Monte la voix complète et calcule les niveaux de bouche de Marc pour la fin."""
import json,subprocess,array,math
T=27.0
# (fichier, début, fin, posé à, gain dB)
S=[("regle.mp3",.04,3.45,13.56,7.8),("regle.mp3",3.66,6.68,17.0,7.8),("fin.mp3",.1,3.5,20.75,4.6),("fin.mp3",5.7,7.15,25.0,5.4)]
f=";".join(f"[{i+1}]aresample=48000,atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-.05:.2f}:d=0.05,volume={g}dB,adelay={int(p*1000)}[s{i}]" for i,(_,a,b,p,g) in enumerate(S))
f+=";[0]aresample=48000,atrim=0:13.3[s9];[s9]"+"".join(f"[s{i}]" for i in range(len(S)))+f"amix=inputs={len(S)+1}:normalize=0,alimiter=limit=0.84:level=0,apad,atrim=0:{T}[o]"
cmd=["ffmpeg","-y","-v","error","-i","../essai-marc-sophie/assets/audio/vo.mp3"]
for s in S: cmd+=["-i",s[0]]
subprocess.run(cmd+["-filter_complex",f,"-map","[o]","-b:a","192k","assets/audio/vo.mp3"],check=True)
raw=subprocess.run("ffmpeg -v error -i assets/audio/vo.mp3 -f s16le -ac 1 -ar 24000 -".split(),capture_output=True).stdout
a=array.array('h',raw);n=800;r=[math.sqrt(sum(x*x for x in a[i:i+n])/n) for i in range(0,len(a)-n,n)]
env=json.load(open("../essai-marc-sophie/env.json"));N=int(T*30)
for k in env: env[k]=(env[k]+[0]*N)[:N]
seg=r[int(20.7*30):N];m=sorted(seg)[int(len(seg)*.95)]
for i in range(int(20.7*30),min(N,len(r))): env["marc"][i]=round(min(1,r[i]/m) if r[i]>m*.12 else 0,2)
json.dump(env,open("env.json","w"))
