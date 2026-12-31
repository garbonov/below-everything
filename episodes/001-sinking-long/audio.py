import sys,json,re,numpy as np
sys.path.insert(0,'/home/claude/voice')
from say import say,save
from script import S
SR=24000;t=1.0;out=[];sc=[]
for d,ls in S:
    q=dict(d=d,t=t,L=[])
    for i,s in enumerate(ls):
        x,_=say(s,'am_michael',.96);k=np.where(abs(x)>.012)[0];x=x[max(0,k[0]-500):k[-1]+2600]
        out.append((t,x));q['L'].append((round(t,3),round(t+len(x)/SR,3),s));t+=len(x)/SR+(.5 if i<len(ls)-1 else 0)
    q['e']=t;sc.append(q);t+=2.3
T=round((t+1.5)*30)/30;n=int(T*SR);v=np.zeros(n+SR)
for a,x in out:i=int(a*SR);v[i:i+len(x)]+=x
v=v[:n];tt=np.arange(n)/SR;rg=np.random.default_rng(4);b=np.zeros(n)
dep=np.interp(tt,[q['t'] for q in sc],np.linspace(0,1,len(sc)))
for f,p in((55,0),(82.4,1),(110,2),(164.8,3)):b+=np.sin(2*np.pi*f*tt+p+.5*np.sin(tt*.23+p))*(1-dep)*.5*(.6+.4*np.sin(tt*.17+p))
for f,p in((36.7,0),(41.2,1),(55,2),(58.3,3)):b+=np.sin(2*np.pi*f*tt+p+.7*np.sin(tt*.19+p))*dep*.75*(.6+.4*np.sin(tt*.13+p))
b*=.04
for p in range(0,n,SR*8):
    m=min(SR*8,n-p);u=np.arange(m)/SR;k=(p//(SR*8))%4;f=[220,261.6,196,246.9][k]*(1 if dep[p]<.4 else .5);b[p:p+m]+=(np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u))*np.exp(-u*.75)*np.minimum(1,u/.03)*.022
ns=np.cumsum(rg.normal(size=n));k=2401;cs=np.cumsum(np.r_[np.zeros(k//2+1),ns,np.zeros(k//2)]);ns=ns-(cs[k:]-cs[:-k])[:n]/k if len(cs)-k>=n else ns-np.interp(np.arange(n),np.arange(0,n,1200),ns[::1200]);ns/=abs(ns).max();b+=ns*.07
def hit(a,w):
    i=int(a*SR);m=min(len(w),n-i)
    if m>0:b[i:i+m]+=w[:m]
u=np.arange(SR*3)/SR
for q in sc[1:-1]:hit(q['t']-.9,np.sin(2*np.pi*640*u)*np.exp(-u*2.6)*.05+np.sin(2*np.pi*640*u)*np.exp(-np.maximum(0,u-.55)*2.6)*(u>.55)*.018+np.sin(2*np.pi*60*u)*np.exp(-u*2.2)*.12)
z=sc[12]['L'][1][0]+2.0;hit(z,(rg.normal(size=SR*3)*np.exp(-u*9)*.28+np.sin(2*np.pi*48*u)*np.exp(-u*2)*.4))
b[-SR*2:]*=np.linspace(1,0,SR*2);save('a.wav',v*.95+b,SR);json.dump(dict(T=T,S=sc),open('tl.json','w'));print(T,sum(len(l.split()) for _,x in S for l in x),[(q['d'],round(q['t'],1)) for q in sc])
