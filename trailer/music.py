# Original score + sound design for the flight. Orchestra: FluidR3 GM samples (MIT licence) played by FluidSynth; effects synthesized.
import json, subprocess, wave, random, numpy as np, mido
from scipy.signal import butter, sosfilt
import clock
P=json.load(open('plan.json')); BAR=P['bar']; E8=BAR/6; N_=clock.counts(P); BM=clock.bars(N_); AT=lambda b:(b+clock.shift(N_,b))*BAR; DUR=AT(clock.END); SR=44100; random.seed(5); rng=np.random.default_rng(5)
NN={'C':0,'C#':1,'D':2,'Eb':3,'E':4,'F':5,'F#':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11}
def m(s): return NN[s[:-1]]+12*(int(s[-1])+1)
# channel: (program, pan, volume)
CH={'flute':(73,70,108),'oboe':(68,52,84),'horn':(60,44,112),'brass':(61,72,100),'tromb':(57,84,104),'tuba':(58,76,100),'str':(48,52,96),'slow':(49,64,88),'trem':(44,58,70),'pizz':(45,76,96),'harp':(46,34,104),'choir':(52,64,104),'ooh':(53,64,84),'timp':(47,60,100),'cel':(8,86,92),'glock':(9,90,72),'cello':(42,74,100),'bass':(43,80,84),'taiko':(116,64,108),'tub':(14,40,84),'trpt':(56,80,92)}
names=list(CH); ev=[]
def ch(n): i=names.index(n); return (i if i<9 else i+1)
STEM={n:('A' if ch(n)<16 else 'B') for n in names}
EV={'A':[],'B':[],'D':[]}
def note(n,p,t,d,v,early=0):
    c=ch(n); st='A' if c<16 else 'B'; c=c if c<16 else c-16; t=max(0,t-early+random.gauss(0,.006)); v=int(max(1,min(127,v+random.gauss(0,3)))); EV[st]+= [(t,1,'on',c,p,v),(t+d,0,'off',c,p,0)]
def drum(p,t,v): EV['D']+= [(max(0,t+random.gauss(0,.003)),1,'on',9,p,int(max(1,min(127,v)))),(t+1.5,0,'off',9,p,0)]
def cc(n,t0,t1,a,b,c=11):
    k=ch(n); st='A' if k<16 else 'B'; k=k if k<16 else k-16
    for i in range(25): EV[st].append((t0+(t1-t0)*i/24,-1,'cc',k,c,int(a+(b-a)*i/24)))
CD={'F':['F2','C3','F3','A3','C4'],'C':['C2','G2','E3','G3','C4'],'Dm':['D2','A2','D3','F3','A3'],'Bb':['Bb1','F2','D3','F3','Bb3'],'Gm':['G1','D2','D3','G3','Bb3'],'A':['A1','E2','C#3','E3','A3'],'D':['D2','A2','D3','F#3','A3'],'Bm':['B1','F#2','D3','F#3','B3'],'G':['G1','D2','D3','G3','B3'],'Asus':['A1','E2','D3','E3','A3']}
H=['Dm','Dm', 'F','C','Dm','Bb','F','C', 'Dm','Bb','F','C','Dm','Gm','A', 'Dm','C','Bb','A','Dm','Gm','A', 'Dm','Bb','F','C','Gm','A', 'D','A','Bm','G','A', 'D','G','D','D']
M={2:'F4 3 C5 3',3:'D5 2 C5 1 G4 3',4:'A4 2 F4 1 A4 3',5:'D5 3 Bb4 2 A4 1',6:'C5 3 A4 2 F4 1',7:'G4 6',
 8:'D4 3 A4 3',9:'Bb4 2 A4 1 G4 1 F4 2',10:'C5 3 A4 2 F4 1',11:'G4 4 E4 2',12:'F4 2 A4 1 D5 3',13:'Bb4 2 A4 1 G4 3',14:'A4 6',
 15:'D4 3 A4 3',16:'G4 2 E4 1 G4 3',17:'F4 2 G4 1 A4 1 F4 2',18:'E4 3 C#4 3',19:'D4 2 F4 1 A4 3',20:'Bb4 3 G4 3',21:'A4 3 C#5 3',
 22:'D5 3 A5 3',23:'Bb5 2 A5 1 G5 1 F5 2',24:'C6 3 A5 2 F5 1',25:'G5 4 E5 2',26:'Bb5 2 A5 1 G5 3',27:'E5 3 A5 3',
 28:'D5 3 A5 3',29:'B5 2 A5 1 E5 3',30:'F#5 2 B5 1 D6 3',31:'D6 2 B5 1 G5 3',32:'E5 2 A5 1 C#6 3',33:'D6 6',34:'B5 3 A5 3',35:'F#5 6'}
# bars are numbered as in the story (clock.py); an extra app plays one more bar of its land's own tune
def mel(b,ins,oct=0,v=90,early=0,leg=1.02):
    t=T0; k=M[b].split()
    for i in range(0,len(k),2): d=int(k[i+1])*E8; note(ins,m(k[i])+12*oct,t,d*leg,v,early); t+=d
def land(b): return -1 if b<2 else 0 if b<8 else 1 if b<15 else 2 if b<22 else 3 if b<28 else 4 if b<33 else 5
titles={t:i for i,t in enumerate(clock.TITLE)}; stat={t+1+k for t,n in zip(clock.TITLE,clock.APPS) for k in range(n)}; sweeps={7,14,21,27}
for rl,b in enumerate(BM):
    h=H[b]; t=T0=rl*BAR; c=[m(x) for x in CD[h]]; L=land(b); up=[x+12 for x in c[2:]]
    if L==-1:
        if b==0: note('bass',m('D2'),0,2*BAR,70); note('cello',m('A2'),0,2*BAR,55); [note('ooh',m(x),.1,2*BAR-.2,58) for x in ('D3','A3','D4')]; cc('ooh',0,2*BAR,60,127); note('trem',m('A4'),.4,2*BAR-.5,34); note('trem',m('D5'),1.2,2*BAR-1.3,34)
        for i,(p,at,d) in enumerate([('A3',2,1),('D4',3,5),('A3',8,1),('D4',9,1),('A4',10,2)]): note('horn',m(p),at*E8,d*E8*1.05,70+i*5,.04)
        if b==1: [note('harp',m(x),t+i*E8/3+BAR*.33,2,50+i*4) for i,x in enumerate(['D3','A3','D4','F4','A4','C5','F5','A5','C6','F6','A6','C7'])]
        continue
    if L==5:
        if b==33:
            for x in ('D2','A2','D3','F#3','A3','D4'): note('brass',m(x),t,2.4*BAR,112); 
            for x in ('D2','D3'): note('tromb',m(x),t,2.2*BAR,112)
            note('tuba',m('D1')+12,t,2.2*BAR,112); note('bass',m('D1'),t,3*BAR,115); note('cello',m('D2'),t,3*BAR,110)
            for x in ('D4','F#4','A4','D5','F#5','A5'): note('str',m(x),t,BAR,112); note('choir',m(x) if x!='A5' else m('A4'),t,BAR,112)
            note('trpt',m('D5'),t,BAR,100); note('trpt',m('A5')-0,t,BAR,84); note('timp',m('D2'),t,3,127); note('taiko',50,t,2,127); note('taiko',43,t+.01,2,120); note('tub',m('D4'),t,5,96); note('tub',m('D5'),t,5,70)
            drum(49,t,112); drum(57,t+.02,96); drum(36,t,127)
            [note('harp',m(x),t+.10+i*.055,3,78) for i,x in enumerate(['D4','F#4','A4','D5','F#5','A5','D6','F#6','A6','D7'])]
            for k in (3,): note('timp',m('A1'),t+k*E8,1,90)
        if b==34:
            for x in ('G3','B3','D4','G4','B4','D5'): note('str',m(x),t,BAR,84,.04); 
            for x in ('B3','D4','G4'): note('choir',m(x),t,BAR,82,.05); note('horn',m(x),t,BAR*.98,72,.03)
            mel(b,'str',0,92,.04); note('timp',m('D2'),t,2,64)
        if b==35:
            for x in ('D3','A3','D4','F#4','A4','D5'): note('slow',m(x),t,1.5*BAR,80,.06)
            for x in ('A3','D4','F#4'): note('choir',m(x),t,1.4*BAR,74,.05); note('horn',m(x)-12,t,1.4*BAR,60,.03)
            [note('cel',m(x),t+i*E8,3,66) for i,x in enumerate(['D5','A5','D6','F#6','A6','D7'])]; [note('harp',m(x),t+i*E8,3,60) for i,x in enumerate(['D3','A3','D4','F#4','A4','D5'])]; note('timp',m('D2'),t,3,52); note('bass',m('D2'),t,1.5*BAR,72)
        continue
    # foundation
    lv=[52,66,74,92,90][L]; note('bass',c[0]+(12 if c[0]<33 else 0) if L<2 else c[0],t,BAR*1.02,lv+8,.03)
    for x in c[1:]: note('slow' if L<3 else 'str',x+(12 if L in (0,4) else 0),t,BAR*1.04,lv-6,.07)
    # figures
    if L in (0,1,4): arp=[c[2],c[3],c[4],c[2]+12,c[4],c[3]]; [note('harp',x+12,t+k*E8,1.4,[62,56,66][min(L,2)] if L!=4 else 74) for k,x in enumerate(arp)]
    if L==0: [note('pizz',x,t+k*E8,.5,62) for k,x in ((0,c[1]+12),(2,c[3]+12),(3,c[1]+12),(5,c[3]+12))]
    if L>=1:
        pat=[0,7,12,7,12,14 if h!='A' else 12]; ac=[1,.66,.82,.92,.7,.86]
        for k,(q,a) in enumerate(zip(pat,ac)):
            r=c[0]+12 if c[0]<34 else c[0]; vv=[0,76,84,100,92][L]*a
            for z in range(2 if L>=3 else 1): note('cello',r+q,t+(k+z*.5)*E8,E8*(.42 if L>=3 else .72),vv*(1 if not z else .72))
            if L>=2: note('pizz' if L==2 else 'str',r+q+12,t+k*E8,E8*.6,vv*.8)
    # melody
    if L==0: mel(b,'flute',1,86,.03); mel(b,'cel',1,52)
    if L==1: mel(b,'oboe',0,88,.03); mel(b,'str',0,74,.05); mel(b,'flute',1,70,.03)
    if L==2: mel(b,'horn',0,98,.03); mel(b,'trem',1,62,.04); (mel(b,'tromb',-1,72,.02) if b>=19 else None)
    if L==3: mel(b,'horn',-1,112,.03); mel(b,'trpt',-1 if b in (23,24) else -1,90,.01); mel(b,'str',0,108,.05); [note('choir',x+12,t,BAR*1.03,100,.06) for x in c[2:]]; [note('brass',x,t,BAR*.95,86) for x in c[1:4]]; note('tuba',c[0]+12 if c[0]<30 else c[0],t,BAR*.95,96)
    if L==4: mel(b,'str',0,112,.05); mel(b,'horn',-1,104,.03); mel(b,'flute',0 if b>29 else 1,84,.03); [note('choir',x+12,t,BAR*1.03,78+(b-28)*8,.06) for x in c[2:]]; [note('brass',x,t,BAR*.95,58+(b-28)*11) for x in c[1:4]]
    # percussion
    if L==1: [drum(54,t+k*E8,v) for k,v in ((0,44),(2,28),(3,38),(5,28))]; note('taiko',45,t,1,62); note('taiko',50,t+3*E8,1,44)
    if L==2: [note('taiko',p,t+k*E8,1,v) for k,p,v in ((0,43,100),(3,47,80),(5,50,62))]; [drum(54,t+k*E8,30+12*(k%3==0)) for k in range(6)]
    if L==3: [note('taiko',p,t+k*E8,1,v) for k,p,v in ((0,41,124),(1.5,50,70),(2,50,82),(3,43,112),(4,50,78),(5,47,96),(5.5,50,80))]; drum(36,t,112); drum(36,t+3*E8,96); [drum(38,t+k*E8/2,24+ (30 if k in (4,10) else 0)) for k in range(12)]; note('timp',m('D2') if h!='A' else m('A1')+12,t,1.4,104)
    if L==4: [note('taiko',p,t+k*E8,1,v) for k,p,v in ((0,43,104),(3,47,90),(5,50,72))]; note('timp',(c[0]+12 if c[0]<33 else c[0]),t,1.4,88)
    # signposts
    if b in titles: drum(49 if L>=1 else 81,t,[60,72,84,116,100][L]); note('timp',m('D2') if L else m('F2'),t,2,[70,88,100,126,104][L]); [note('glock',up[i%3]+12+12*(i//3),t+.05+i*.07,2,58) for i in range(6)]
    if b in stat: [note('cel' if L<3 else 'glock',up[i]+12,t+.02+i*.09,1.6,64+6*(L>1)) for i in range(3)]
    if b in sweeps or b==32:
        n=22; v1=[0,84,96,104,112][L] if b!=32 else 126
        for i in range(n): note('timp',c[0]+12 if c[0]<34 else c[0],t+BAR*.4+i*BAR*.6/n,.12,30+(v1-30)*(i/n)**1.6)
        for i in range(30): drum(59 if i%2 else 51,t+BAR*.25+i*BAR*.75/30,8+ (34 if L<3 else 58)*(i/30)**2)
        sc=sorted({(x%12) for x in c[2:]}); g=[60+12*o+x for o in range(3) for x in sc]; [note('harp',p,t+BAR*.62+i*BAR*.36/len(g),1.5,52+i*4) for i,p in enumerate(g)]
    if b==31 or b==32: [note('trem',x+24,t,BAR,60+20*(b-31)) for x in c[2:]]
def render(st):
    mid=mido.MidiFile(ticks_per_beat=960); tr=mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000)); tk=lambda t:int(round(t*1920))
    if st=='D': tr.append(mido.Message('program_change',channel=9,program=48))
    for n,(pr,pan,vol) in CH.items():
        c=ch(n)
        if ('A' if c<16 else 'B')!=st: continue
        c=c if c<16 else c-16; tr.append(mido.Message('program_change',channel=c,program=pr)); tr.append(mido.Message('control_change',channel=c,control=7,value=vol)); tr.append(mido.Message('control_change',channel=c,control=10,value=pan))
    last=0
    for e in sorted(EV[st],key=lambda e:(tk(e[0]),e[1])):
        k=tk(e[0]); a=dict(channel=e[3],time=k-last); last=k
        tr.append(mido.Message('note_on',note=e[4],velocity=e[5],**a) if e[2]=='on' else mido.Message('note_off',note=e[4],velocity=0,**a) if e[2]=='off' else mido.Message('control_change',control=e[4],value=e[5],**a))
    mid.save(f'st{st}.mid'); subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','0.45','-o','synth.polyphony=1024','-r',str(SR),'-F',f'st{st}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'st{st}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    w=wave.open(f'st{st}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).T/32768.; return x
N=int(DUR*SR); mix=np.zeros((2,N+SR*6))
from concurrent.futures import ThreadPoolExecutor
for x,g in zip(ThreadPoolExecutor(3).map(render,['A','B','D']),(1,1,.75)): n=min(x.shape[1],mix.shape[1]); mix[:,:n]+=x[:,:n]*g
print('orchestra peak',abs(mix).max().round(2)); F=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
# ---- effects ----
fx=np.zeros_like(mix); ts=lambda d:np.arange(int(d*SR))/SR
def add(x,t,pan=0.):
    i=int(t*SR); i=max(0,i); n=min(len(x),fx.shape[1]-i); p=np.asarray(pan)*np.ones(len(x)); fx[0,i:i+n]+=(x*np.sqrt((1-p)/2))[:n]; fx[1,i:i+n]+=(x*np.sqrt((1+p)/2))[:n]
def whoosh(d,pk,g,lo=250,hi=2400): t=ts(d); e=np.where(t<pk,(t/pk)**2.2,np.exp(-(t-pk)*5/(d-pk))); n=rng.standard_normal(len(t)); return (F(n,[lo,lo*3],'band')*(1-e*.5)+F(n,[lo*2,hi],'band')*e)*e*g
for l,tb in zip(P['lands'],clock.TITLE):
    tb=AT(tb)
    t=ts(2.6); add(F(rng.standard_normal(len(t)),110,'low')*np.sin(np.pi*np.minimum(1,t/2.6))**1.5*.9,tb-.7)          # land rising
    add(whoosh(1.1,.5,.10),tb+.9*BAR-.45)
    for k in range(len(l['apps'])): t0=tb+(k+1.93)*BAR; s=-1 if k%2 else 1; x=whoosh(.95,.42,.085); add(x,t0-.42,np.linspace(.2*s,.9*s,len(x)))
for b in sweeps: add(whoosh(2.4,1.0,.12,160,1500),AT(b)-.2)
t=ts(2.6)                                                                                                             # whale song
for f0,f1,o,g in ((150,235,0,.07),(230,170,.55,.06),(300,420,1.0,.035)):
    u=ts(1.5); f=f0+(f1-f0)*np.sin(u/1.5*np.pi/2)**2+6*np.sin(2*np.pi*4.5*u); ph=2*np.pi*np.cumsum(f)/SR; add((np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.sin(np.pi*u/1.5)**1.2*g,AT(21.05)+o,.1)
t=ts(1.5); e=np.minimum(1,t/.12)*np.exp(-np.maximum(0,t-.5)*4); f=95-30*t; ph=2*np.pi*np.cumsum(f*(1+.05*rng.standard_normal(len(t)).cumsum()/np.sqrt(len(t))))/SR; add(np.tanh(3*(np.sin(ph)+.6*np.sin(2.02*ph)+.5*F(rng.standard_normal(len(t)),[120,900],'band')*(1+np.sin(2*np.pi*27*t))))*e*.11,AT(22.08),-.2)   # dragon
add(whoosh(1.5,.45,.22,180,1900),AT(22.24),np.linspace(-.3,.6,int(1.5*SR)))
add(whoosh(3.8,3.3,.13,140,3000),AT(31.4))
# ---- hall + master ----
def ir(sec,sd): r=np.random.default_rng(sd); t=ts(sec); x=r.standard_normal(len(t))*np.exp(-t*6.9/sec); x=F(x,6000,'low')*.55+F(x,1700,'low')*.6; x[:int(.022*SR)]=0; return x/np.sqrt((x**2).sum())
def conv(x,h): k=1<<int(np.ceil(np.log2(len(x)+len(h)))); return np.fft.irfft(np.fft.rfft(x,k)*np.fft.rfft(h,k),k)[:len(x)]
s=mix/abs(mix).max()+fx*.9; wet=np.stack([conv(s[i],ir(3.0,i+1)) for i in (0,1)]); y=F(s+.34*wet,28,'high')[:,:N]
env=np.ones(N); 
for (a,g) in []: pass
f=int(1.7*SR); y[:,-f:]*=np.linspace(1,0,f)**1.5
# glue compressor (slow), then soft limit
p=np.sqrt(F((y**2).mean(0),3,'low',1).clip(1e-9)); gr=np.minimum(1,(p/.085)**-.22); y*=gr; y=y-.5*F(y,150,'low',1)+.85*F(y,3200,'high',1); y/=np.percentile(abs(y),99.97)*1.12; y=np.tanh(y)*.9
wave_=wave.open('score.wav','wb'); wave_.setnchannels(2); wave_.setsampwidth(2); wave_.setframerate(SR); wave_.writeframes((y.T*32767).astype('<i2').tobytes()); wave_.close()
print('rms/bar',' '.join(f"{b}:{20*np.log10(np.sqrt((y[:,int(b*BAR*SR):int((b+1)*BAR*SR)]**2).mean())+1e-9):.0f}" for b in range(len(BM))))

X=abs(np.fft.rfft(y.mean(0)))**2; fr=np.fft.rfftfreq(N,1/SR); print('octaves dB',' '.join(f"{int(f)}:{10*np.log10(X[(fr>=f)&(fr<2*f)].sum()/X.sum()):.0f}" for f in (31,62,125,250,500,1000,2000,4000,8000)))
def chroma(b,d=1): z=y.mean(0)[int(b*BAR*SR):int((b+d)*BAR*SR)]; Z=abs(np.fft.rfft(z*np.hanning(len(z))))**2; q=np.fft.rfftfreq(len(z),1/SR); k=(q>110)&(q<1200); pc=np.round(12*np.log2(q[k]/440)+69).astype(int)%12; c=np.bincount(pc,Z[k],12); return ' '.join('C C# D Eb E F F# G Ab A Bb B'.split()[i] for i in np.argsort(-c)[:4])
for b in range(0,len(BM),3): print(b,H[BM[b]],'->',chroma(b))
