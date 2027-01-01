"""Narration (Kokoro, Apache-2.0) and the sound bed."""
import numpy as np,glob,os,wave
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','.voice');SR=24000;_K=None
def say(text,voice='am_michael',speed=.97):
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        z=D+'/voices.npz'
        if not os.path.exists(z):np.savez(z,**{os.path.basename(f)[:-4]:np.fromfile(f,'<f4').reshape(-1,1,256) for f in glob.glob(D+'/js/package/voices/[ab]*.bin')})
        _K=Kokoro(D+'/model.onnx',z)
    x,sr=_K.create(text,voice=voice,speed=speed,lang='en-us');assert sr==SR
    k=np.where(abs(x)>.012)[0];return x[max(0,k[0]-500):k[-1]+2600]
def save(p,x):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def build(scenes,wav,lead=.35,gap=.5,scene_gap=1.2,tail=1.0,dark=(0,1),hits=(),speed=.97):
    """scenes=[[sentence,...],...]; a sentence may be (text,pause_after,speed) to vary the pace -> writes wav, returns (T,[{t,e,L:[(start,end,text)]}]). dark: how dark the drone is at start and end (0-1)."""
    t=lead;o=[];S=[]
    for ls in scenes:
        q=dict(t=t,L=[])
        for i,s in enumerate(ls):
            s,g,v=(s,gap,speed) if isinstance(s,str) else s;x=say(s,speed=v);o.append((t,x));q['L'].append((round(t,3),round(t+len(x)/SR,3),s));t+=len(x)/SR+(g if i<len(ls)-1 else 0)
        q['e']=t;S.append(q);t+=scene_gap
    T=round((t-scene_gap+tail)*30)/30;n=int(T*SR);v=np.zeros(n+SR);tt=np.arange(n)/SR;b=np.zeros(n);d=np.linspace(dark[0],dark[1],n);rg=np.random.default_rng(4)
    for a,x in o:i=int(a*SR);v[i:i+len(x)]+=x[:len(v)-i]
    for f,p in((55,0),(82.4,1),(110,2),(164.8,3)):b+=np.sin(2*np.pi*f*tt+p+.5*np.sin(tt*.23+p))*(1-d)*.5*(.6+.4*np.sin(tt*.17+p))
    for f,p in((36.7,0),(41.2,1),(55,2),(58.3,3)):b+=np.sin(2*np.pi*f*tt+p+.7*np.sin(tt*.19+p))*d*.75*(.6+.4*np.sin(tt*.13+p))
    b*=.04
    for k,p in enumerate(range(0,n,SR*6)):
        m=min(SR*6,n-p);u=np.arange(m)/SR;f=[220,261.6,196,246.9][k%4]*(1 if d[p]<.4 else .5);b[p:p+m]+=(np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u))*np.exp(-u*.75)*np.minimum(1,u/.03)*.022
    u=np.arange(SR*3)/SR
    for a in [q['t']-.5 for q in S[1:]]+list(hits):
        i=max(0,int(a*SR));w=np.sin(2*np.pi*640*u)*np.exp(-u*2.6)*.05+np.sin(2*np.pi*60*u)*np.exp(-u*2.2)*.12;m=min(len(w),n-i);b[i:i+m]+=w[:m]
    b[-SR:]*=np.linspace(1,.2,SR);save(wav,v[:n]*.95+b);return T,S
