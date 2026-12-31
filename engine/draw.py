"""Shared drawing helpers (skia). Colours are ARGB ints. t is seconds."""
import math,random,skia,subprocess,os,sys,json
from lib1 import P,ease,out,ramp,TFB,TFM,WHITE
Y=0xFFF5B52E;CY=0xFF7FF5E4;RED=0xFFE0244E;SOFT=0xFFD3E6F0
def glow(c,x,y,r,co,a):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[skia.ColorSetA(co,int(255*a)),skia.ColorSetA(co,0)]));c.drawCircle(x,y,r,p)
def fsh(c,x,y,s,co,t=0,a=1):
    c.save();c.translate(x,y);c.scale(s,abs(s));q=skia.Path();q.moveTo(34,0);q.cubicTo(18,-17,-12,-15,-26,0);q.cubicTo(-12,15,18,17,34,0);w=math.sin(t*9+x)*6
    q.moveTo(-22,0);q.lineTo(-46,-15+w);q.lineTo(-39,w*.5);q.lineTo(-46,15+w);q.close();c.drawPath(q,P(co,a));c.restore()
def diver(c,x,y,s,co,t):
    c.save();c.translate(x,y);c.rotate(18);c.scale(s,s);k=math.sin(t*4)*13
    c.drawRoundRect(skia.Rect(-62,-24,52,22),22,22,P(co));c.drawCircle(78,-4,23,P(co));c.drawRoundRect(skia.Rect(-46,-50,34,-26),12,12,P(0xFFF2B134))
    for z in(1,-1):
        q=skia.Path();q.moveTo(-52,4*z);q.lineTo(-104,8*z+k*z);q.lineTo(-150,2*z+k*z*1.7);c.drawPath(q,P(co,1,17));c.drawLine(-150,2*z+k*z*1.7,-190,-6*z+k*z*2.2,P(0xFFF2B134,1,13))
    q=skia.Path();q.moveTo(26,10);q.lineTo(62,46);q.lineTo(102,40);c.drawPath(q,P(co,1,14));c.drawRoundRect(skia.Rect(82,-14,102,6),6,6,P(0xFFBDEFFF));c.restore()
def sub(c,x,y,t,lamp):
    if lamp>0:
        for s in(-1,1):
            q=skia.Path();q.moveTo(x+s*62,y+92);q.lineTo(x+s*62-150,y+760);q.lineTo(x+s*62+150,y+760);q.close()
            c.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y+92),(0,y+760)],[skia.Color(255,240,190,int(105*lamp)),skia.Color(255,240,190,0)])))
    c.save();c.translate(x,y);c.rotate(math.sin(t*1.3)*3.5);Y,D=0xFFF5B52E,0xFFB9791A
    c.drawRoundRect(skia.Rect(-34,-136,34,-84),12,12,P(D));c.drawCircle(0,0,104,P(Y));c.save();q=skia.Path();q.addCircle(0,0,104);c.clipPath(q,True);c.drawCircle(-34,-28,120,P(0xFFFFCB57));c.drawRect(skia.Rect(-110,50,110,66),P(D));c.restore()
    c.drawCircle(0,-6,60,P(D));glow(c,0,-6,110,0xFFFFE9A8,.35*lamp);c.drawCircle(0,-6,47,P(0xFFFFF0C2 if lamp>.4 else 0xFFBFEFFA))
    c.drawCircle(0,-10,17,P(0xFF27313D));c.drawOval(skia.Rect(-28,8,28,50),P(0xFF27313D));c.drawCircle(0,-6,53,P(D,1,11))
    for s in(-1,1):c.drawRoundRect(skia.Rect(s*62-19,64,s*62+19,98),9,9,P(0xFF4A5563))
    c.restore()
rgb=lambda h:((h>>16)&255,(h>>8)&255,h&255)
ST=[(0,0x4FD3E6,0x1688B8),(40,0x1C9CCB,0x0D5E94),(200,0x0C5C93,0x073458),(332,0x083F6B,0x05253F),(1000,0x04121F,0x020A13),(3800,0x030C16,0x01060C),(10935,0x02070E,0x010306)]
def col(d,k):
    for (a,*x),(b,*y) in zip(ST,ST[1:]):
        if d<=b:f=(d-a)/(b-a);p,q=rgb(x[k]),rgb(y[k]);return skia.Color(*[int(u+(v-u)*f) for u,v in zip(p,q)])
    return skia.Color(*rgb(ST[-1][k+1]))
def tx(c,s,x,y,z,co=WHITE,a=1,f=None,al=0):
    if a<=0:return
    q=skia.Font(f or TFB,z);q.setSubpixel(True);w=q.measureText(s);x-=w*al;c.drawString(s,x,y,q,P(0xFF010810,.55*a,z*.16));c.drawString(s,x,y,q,P(co,a))
def tag(c,big,small,x,y,a,co=Y,al=0):tx(c,big,x,y+(1-a)*16,64,co,a,al=al);tx(c,small,x,y+44+(1-a)*16,31,0xFFD3E6F0,a,TFM,al)
def poly(pts,close=True):
    q=skia.Path();q.moveTo(*pts[0]);[q.lineTo(*p) for p in pts[1:]]
    if close:q.close()
    return q
def cub(*a):
    q=skia.Path();q.moveTo(*a[0])
    for z in a[1:]:q.cubicTo(*z)
    q.close();return q
def person(c,x,y,s,co):c.drawCircle(x,y-46*s,11*s,P(co));c.drawRoundRect(skia.Rect(x-12*s,y-34*s,x+12*s,y),9*s,9*s,P(co))
def jelly(c,x,y,s,t,k):
    p=1+.09*math.sin(t*2.4+k);y+=math.sin(t*.8+k)*22;glow(c,x,y,210*s,0xFF8FD8FF,.22);q=skia.Path();q.addArc(skia.Rect(x-88*s*p,y-90*s,x+88*s*p,y+90*s),180,180);q.close();c.drawPath(q,P(0xFFB7E3FF,.72))
    for i in range(7):
        z=x+(i-3)*24*s;q=skia.Path();q.moveTo(z,y);q.cubicTo(z+18*math.sin(t*2+i),y+90*s,z-22*math.sin(t*2+i+1),y+170*s,z+15*math.sin(t*1.6+i),y+260*s);c.drawPath(q,P(0xFFB7E3FF,.5,5*s))

def fr(draw,t,W,H):
    s=skia.Surface(W,H);draw(s.getCanvas(),t);return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def sheet(draw,ts,W,H,path,cols=6,w=380):
    from PIL import Image
    h=round(w*H/W);im=Image.new('RGB',(cols*w,((len(ts)+cols-1)//cols)*h))
    for k,t in enumerate(ts):im.paste(Image.fromarray(fr(draw,t,W,H)).convert('RGB').resize((w,h),3),(k%cols*w,k//cols*h))
    im.save(path)
def render(draw,T,W,H,audio,dst,crf=20,parts=None):
    """Forks one encoder per CPU, joins, adds audio at -14 LUFS."""
    N=parts or os.cpu_count();n=round(T*30);pids=[]
    for i in range(N):
        pid=os.fork()
        if pid==0:
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf',str(crf),'-preset','fast','-pix_fmt','yuv420p',f'_p{i}.mp4'],stdin=subprocess.PIPE)
            for k in range(n*i//N,n*(i+1)//N):ff.stdin.write(fr(draw,k/30,W,H).tobytes())
            ff.stdin.close();os._exit(ff.wait())
        pids.append(pid)
    assert all(os.waitpid(p,0)[1]==0 for p in pids),'render failed'
    open('_l.txt','w').write(''.join(f"file _p{i}.mp4\n" for i in range(N)))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','_l.txt','-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',dst],check=True)
    for i in range(N):os.remove(f'_p{i}.mp4')
    os.remove('_l.txt')
def cap(c,q,t,x=500,y=1420,maxw=880,size=74,n=24):
    """Vertical-video captions. q=(start,end,text)."""
    a0,b0,s0=q;g=[[]]
    for w in s0.split():
        if g[-1] and sum(len(z)+1 for z in g[-1])+len(w)>n:g.append([])
        g[-1].append(w)
    ln=[len(' '.join(z))+1 for z in g];k=(t-a0)/(b0-a0);s=0
    if t>b0+.35:return
    for z,l in zip(g,ln):
        if k<(s+l)/sum(ln) or z is g[-1]:
            tx_=' '.join(z);f=skia.Font(TFB,size);f.setSize(size*min(1,maxw/f.measureText(tx_)));tx(c,tx_,x,y,f.getSize(),al=.5);return
        s+=l
