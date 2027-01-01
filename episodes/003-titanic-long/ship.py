"""The bow section in world units (12 units = 1 m). Bow at x=0 facing left, so we look at the port side."""
import sys;sys.path.insert(0,'../../engine')
from draw import *
cl=lambda x,a=0,b=1:max(a,min(b,x))
def mix(a,b,k):
    k=cl(k);return skia.Color(*[int(((a>>s)&255)*(1-k)+((b>>s)&255)*k) for s in(16,8,0)])
def sheer(x):return 10*x/470
def sag(x):return max(0,(x-1130)/300)**2*62
def floor(x):return 205-62*math.exp(-((x-70)/250)**2)+5*math.sin(x/71)+3*math.sin(x/23+1)
TEAR=[(1500,14),(1478,60),(1496,92),(1452,130),(1470,170),(1436,205),(1446,240)]
def hull():
    q=skia.Path();q.moveTo(0,0);q.lineTo(470,sheer(470))
    q.lineTo(478,46);q.lineTo(638,48);q.lineTo(640,12)
    for x in range(680,1500,40):q.lineTo(x,12+sag(x))
    for x,y in TEAR:q.lineTo(x,y+sag(x)*max(0,1-(y-14)/190))
    q.lineTo(40,240);q.cubicTo(18,200,14,120,0,0);q.close();return q
HULL=hull();R0=random.Random(7)
# superstructure modules: (x,y,w,h,level,fall start)
MOD=[]
for lv,(x0,x1,y,h) in enumerate([(642,1452,-26,38),(656,1420,-60,34),(690,1350,-90,30),(684,884,-116,27)]):
    x=x0
    while x<x1-20:
        w=min(44,x1-x);MOD.append((x,y,w,h,lv,((3-min(lv,3))*.14+R0.random()*.3)*.78));x+=w
RUS=[]
for i in range(150):
    x=R0.uniform(14,1440);e=sheer(x) if x<470 else 47 if x<640 else 12+sag(x);RUS.append((x,e+R0.uniform(-1,3),R0.uniform(8,34),R0.uniform(2,5),R0.random()))
PORT=[(x,y) for y in(40,72,104) for x in range(92,1420,27) if not(470<x<645 and y<60)]
for x,y in PORT:
    if R0.random()<.5:RUS.append((x+R0.uniform(-4,4),y+4+sag(x)*.6,R0.uniform(6,24),R0.uniform(1.5,3.6),R0.random()))
CELL=[(x,y,R0.random()) for x in range(0,1500,50) for y in range(0,240,40)]
BOIL=[(770+i*88,150) for i in range(8)]
STREAK=[(R0.uniform(10,1440),R0.uniform(10,120),R0.uniform(20,90),R0.uniform(1,6),R0.random()) for _ in range(260)]
def rusticle(c,x,y,l,w,k,a=1):
    q=skia.Path();q.moveTo(x-w,y);q.cubicTo(x-w*.9,y+l*.45,x-w*.25,y+l*.6,x+w*.15*math.sin(k*9),y+l);q.cubicTo(x+w*.4,y+l*.6,x+w*.9,y+l*.4,x+w,y);q.close()
    c.drawPath(q,P(mix(0xFF9A4217,0xFFD9822B,k),a));c.drawLine(x-w*.35,y+1,x-w*.1,y+l*.7,P(0xFFF0B060,.45*a,max(.4,w*.16)))
def module(c,x,y,w,h,lv,wire,rust,R,k):
    if wire:
        c.drawRect(skia.Rect(x,y,x+w,y+h),P(CY,.75,1.1))
        for j in range(3):c.drawRect(skia.Rect(x+5+j*13,y+8,x+13+j*13,y+20),P(CY,.5,.8))
        return
    c.drawRect(skia.Rect(x,y,x+w+.6,y+h),P(mix(0xFFDAD6C6,mix(0xFF7E5A3C,0xFF9A6A42,k),rust)))
    c.drawRect(skia.Rect(x-2,y-3,x+w+2,y+1),P(mix(0xFFF3EFE2,0xFFA9713F,rust)))
    n=3
    for j in range(n):
        xx=x+4+j*(w-4)/n;c.drawRoundRect(skia.Rect(xx,y+8,xx+8,y+8+h*.38),1.5,1.5,P(0xFF120E0C))
    if rust>.1:
        for j in range(4):
            g=(k*7.3+j*.37)%1;rusticle(c,x+g*w,y-1,(5+13*((k*3+j*.61)%1))*R,1.2+2*g,g)
def boiler(c,x,y,a=1,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,0,38,P(0xFF5B3A28,a));c.drawCircle(-3,-3,34,P(0xFF8A5533,a))
    for i in range(18):
        b=i*math.pi/9;c.drawCircle(33*math.cos(b),33*math.sin(b),1.6,P(0xFF3A2317,a))
    for xx in(-17,0,17):c.drawCircle(xx,14,7.5,P(0xFF20130D,a));c.drawCircle(xx,14,7.5,P(0xFFB97B47,a,1.6))
    for i in range(12):c.drawCircle(-16+(i%6)*6.4,-16+(i//6)*7,1.7,P(0xFF2A1810,a))
    c.restore()
def railing(c,a=1,fall=0,wire=False,rust=1,coral=0,t=0):
    co=CY if wire else mix(0xFFE9E4D4,0xFFB8702F,rust)
    def seg(x0,x1,a):
        x=x0
        while x<=x1:c.drawLine(x,sheer(x),x,sheer(x)-13,P(co,a,1.5));x+=9.2
        for h in(13,8.6,4.2):c.drawLine(x0,sheer(x0)-h,x1,sheer(x1)-h,P(co,a,1.1 if h<13 else 1.8))
        if rust>.5 and not wire:
            for j in range(int((x1-x0)/4)):
                g=(j*.618)%1;rusticle(c,x0+j*4+g,sheer(x0+j*4)-13,(2+6*g)*rust,.8,g,a)
    seg(64,464,a);c.save()
    if fall>0:
        k=ease(fall);yy=(floor(30)-4)*fall*fall
        c.translate(-26*k,yy);c.rotate(-14*math.sin(min(1,fall)*math.pi)-4*k,36,0)
    seg(5,60,a)
    if coral:
        for x,h,s in((14,17,1),(27,12,2),(41,19,3),(54,11,4)):(bamboo if s%2 else chryso)(c,x,sheer(x)-12,h*coral,t,s)
    c.restore()
def bamboo(c,x,y,h,t,seed,a=1):
    r=random.Random(seed)
    for i in range(5):
        b=(i-2)*.32+r.uniform(-.1,.1);l=h*r.uniform(.7,1);px,py=x,y;n=9
        for j in range(n):
            f=j/n;an=b+math.sin(t*.9+seed+f*2)*.07*f+b*.5*f;nx=px+math.sin(an)*l/n;ny=py-math.cos(an)*l/n
            c.drawLine(px,py,nx,ny,P(0xFFF7C9B4,a,h*.055*(1-.5*f)));c.drawCircle(px,py,h*.03,P(0xFF8B3E4E,a))
            s=1 if j%2 else -1;c.drawCircle(nx+s*h*.035,ny,h*.026,P(0xFFFFE6DA,a));px,py=nx,ny
def chryso(c,x,y,h,t,seed,a=1):
    def br(x,y,l,an,d):
        an+=math.sin(t*.8+seed+d)*.03;nx=x+math.sin(an)*l;ny=y-math.cos(an)*l;c.drawLine(x,y,nx,ny,P(mix(0xFFD98A2B,0xFFFFD98A,1-d/4),a,h*.02*(d+.5)*.7))
        if d:br(nx,ny,l*.74,an-.42,d-1);br(nx,ny,l*.7,an+.38,d-1)
        else:c.drawCircle(nx,ny,h*.03,P(0xFFFFEFC2,a))
    br(x,y,h*.34,0,4)
def squat(c,x,y,s,t,flip=1):
    c.save();c.translate(x,y);c.scale(s*flip,s);W1=0xFFF4F1E8;k=math.sin(t*3)*2
    for i in range(3):
        for z in(-1,1):
            q=skia.Path();q.moveTo(-4+i*6,0);q.lineTo(z*12-4+i*6,-9+k*(1 if i%2 else -1));q.lineTo(z*17-4+i*6,6);c.drawPath(q,P(0xFFD9D3C2,1,1.8))
    c.drawOval(skia.Rect(-16,-8,14,6),P(W1))
    for i in range(3):c.drawArc(skia.Rect(-15+i*8,-8,-5+i*8,6),90,180,False,P(0xFFC9C0A8,1,1.2))
    for z in(0,1):
        c.drawLine(10,-3+z*4,30,-15+z*9+k,P(W1,1,3));c.drawOval(skia.Rect(28,-20+z*9+k,42,-13+z*9+k),P(W1))
    c.drawCircle(13,-6,1.8,P(0xFF26201C));c.restore()
def brittle(c,x,y,s,t):
    for i in range(5):
        b=i*1.256+.3;q=skia.Path();q.moveTo(x,y);q.cubicTo(x+math.cos(b)*s*8,y+math.sin(b)*s*4,x+math.cos(b+.5)*s*15,y+math.sin(b+.5)*s*7+math.sin(t+i)*s,x+math.cos(b+.1+.2*math.sin(t*.7+i))*s*24,y+math.sin(b)*s*9);c.drawPath(q,P(0xFFE8B9A0,1,s*1.7))
    c.drawOval(skia.Rect(x-5*s,y-3.4*s,x+5*s,y+3.4*s),P(0xFFC96F5B))
def mast(c,rust,a,wire):
    co=CY if wire else mix(0xFFD9A860,0xFF7B4A2A,rust);c.drawLine(338,8,700,-112,P(co,a,1.4 if wire else 8));c.drawLine(560,-66,566,-84,P(co,a,1.4 if wire else 9))
def decks(c,f,a):
    """internal decks, seen by x-ray. f: how far they have folded down."""
    for j,y in enumerate((48,82,116,150)):
        for i in range(17):
            x=60+i*82
            if x<640 and j==0:continue
            d=ease(f*1.7-((i*.37+j*.2)%1)*.7)*(205-y-j*4);r=(18*(1 if i%2 else -1))*ease(f*1.7-((i*.37+j*.2)%1)*.7)
            c.save();c.translate(x+41,y+d+sag(x)*.5);c.rotate(r);c.drawRect(skia.Rect(-41,-2.2,41,2.2),P(0xFFE0A35C,a));c.drawLine(-38,0,-38,32*(1-f),P(0xFFB77B45,a*(1-f),2));c.restore()
def ship(c,t,D=0,R=1,rust=1,xray=0,wire=False,fall=0,coral=0,fold=0,rail=1):
    p=[cl(D-i) for i in range(5)];rust=1 if D>0 else rust
    # back layer: inside
    if D>0 or xray>0:
        q=skia.Path(HULL);c.save();c.clipPath(q,True);k=max(ease((p[3]-.1)/.8),0)
        c.drawRect(skia.Rect(0,0,640,240),P(0xFF120C0A,1-k));c.drawRect(skia.Rect(640,0,1500,240),P(0xFF120C0A,(1-k)*(1-ease(p[2]*1.2-.1))));c.restore()
        bs=1-.5*ease(p[4]);ba=1-ease((p[4]-.5)/.5)
        if ba>0 and (p[2]>0 or xray>0):
            for x,y in BOIL:boiler(c,x,y+28*ease(p[4]),ba,bs)
        decks(c,fold,cl(1-p[2]*1.5))
        db=1-ease((p[4]-.2)/.7);c.drawRect(skia.Rect(60,212,1440,226),P(0xFF6B4128,db));
        for x in range(60,1440,23):c.drawLine(x,212,x,226,P(0xFF2A1810,db,2))
    # hull plates
    hc=mix(0xFF191B20,0xFF5E3520,rust)
    def skin():
        c.drawPath(HULL,P(hc));c.save();c.clipPath(HULL,True)
        c.drawRect(skia.Rect(0,0,1500,18),P(mix(0xFFE5E0D0,0xFF7A4A2A,rust),.55))
        for x,y,h,w,k in STREAK:c.drawRect(skia.Rect(x,y,x+w,y+h),P(mix(0xFF8A4A22,0xFF3A2016,k),.5*rust))
        for y in(40,80,120,160):c.drawLine(0,y,1500,y,P(0xFF000000,.28,1))
        for i in range(0,31):
            for j in range(6):xx=i*50+(25 if j%2 else 0);c.drawLine(xx,j*40,xx,j*40+40,P(0xFF000000,.2,.8))
        for x,y in PORT:
            yy=y+sag(x)*.6;c.drawCircle(x,yy,4.4,P(mix(0xFFB9975A,0xFF8F5426,rust)));c.drawCircle(x,yy,3.1,P(0xFF0A0808))
        c.restore();c.drawRoundRect(skia.Rect(58,44,72,58),4,4,P(0xFF1A100C)) # hawse
        c.drawPath(poly([(65,52),(60,82),(54,78),(58,90),(67,94),(77,89),(80,77),(74,82),(69,52)]),P(mix(0xFF2B2E34,0xFF7A4322,rust)))
    def rstk(g=lambda x,y:1):
        if R*rust>0:
            for x,y,l,w,k in RUS:
                a=g(x,y)
                if a>0:rusticle(c,x,y,l*R*rust,w,k,a)
    if wire:
        c.drawPath(HULL,P(CY,.95,2));c.save();c.clipPath(HULL,True)
        for y in range(20,240,20):c.drawLine(0,y,1500,y,P(CY,.28,.8))
        for x in range(0,1500,25):c.drawLine(x,0,x+6,240,P(CY,.28,.8))
        for x,y in PORT:c.drawCircle(x,y+sag(x)*.6,4,P(CY,.8,1))
        c.restore()
    else:
        pl=max(p[2],p[3])
        if xray>0:c.saveLayerAlpha(None,int(255*(1-.82*xray)))
        if pl<=0:skin();rstk()
        else:
            for x,y,k in CELL:
                mid=x>=620 and y<160
                f=cl((p[2]*1.5-k*.5)) if mid else 0
                f=max(f,cl(p[3]*1.9-.9*(y/200)*.6-k*.4))
                if f>=1:continue
                c.save();c.translate(0,(190-y)*f*f*.9);c.rotate((k-.5)*90*f,x+25,y+20);c.clipRect(skia.Rect(x-.3,y-.3,x+50.3,y+40.3));
                if f>.6:c.saveLayerAlpha(None,int(255*(1-f)/.4))
                skin()
                if f>.6:c.restore()
                c.restore()
            rstk(lambda x,y:1-cl(max(p[2]*2 if x>=620 else 0,p[3]*3)))
        if xray>0:c.restore()
    # superstructure
    for x,y,w,h,lv,s in MOD:
        f=cl((p[0]-s)/.42);yy=y+sag(x)
        if f>=1:continue
        k=(x*.137+lv*.3)%1;c.save();c.translate(0,f*f*(150-yy));c.rotate((k-.5)*100*f,x+w/2,yy+h/2)
        if xray>0 or f>.6:c.saveLayerAlpha(None,int(255*(1-.75*xray)*cl((1-f)/.4)))
        module(c,x,yy,w,h,lv,wire,rust,R,k)
        if xray>0 or f>.6:c.restore()
        c.restore()
    a=1-cl(p[0]*2.5)
    if a>0:mast(c,rust,a,wire)
    dk=CY if wire else mix(0xFF8E8A7E,0xFF8A4F29,rust);a=1-cl(p[3]*2.5)
    if a>0:
        st=1.4 if wire else 0
        for x,w,h in((92,12,9),(120,12,9),(190,26,11),(236,12,9),(292,54,7),(400,20,10)):c.drawRoundRect(skia.Rect(x,sheer(x)-h,x+w,sheer(x)+1),2,2,P(dk,a,st))
        c.drawLine(70,sheer(70),70,-24,P(dk,a,st or 4));c.drawLine(70,-24,102,-34,P(dk,a,st or 3)) # anchor crane
        if rail:railing(c,a*rail,fall,wire,rust,coral,t)
def mound(c,D):
    k=ease(D/5)
    if k<=0:return
    q=skia.Path();q.moveTo(-10,260);r=random.Random(3);hs=[r.uniform(.55,1) for _ in range(40)]
    for i in range(39):
        x=10+i*38.5;e=math.sin(math.pi*i/38)**.35;q.quadTo(x-19,floor(x)+14-74*k*e*hs[i],x,floor(x)+14-60*k*e*hs[i+1])
    q.lineTo(1500,260);q.close();c.drawPath(q,P(0xFF7A3E1D));c.save();c.clipPath(q,True)
    for i in range(420):
        x=r.uniform(0,1490);y=r.uniform(110,240);s=r.uniform(2,9);c.drawRect(skia.Rect(x,y,x+s*2,y+s*.7),P(r.choice([0xFF9C5326,0xFF4D2614,0xFFC77A35,0xFF60301A]),.7))
    c.restore()
def mud(c,front=True,x0=-3000,x1=4500):
    q=skia.Path();q.moveTo(x0,1600)
    for x in range(x0,x1,22):q.lineTo(x,floor(x)+(0 if front else -14))
    q.lineTo(x1,1600);q.close()
    c.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,130),(0,620)],[0xFF6F6A55 if front else 0xFF4A4A3E,0xFF1B1E1A])))
    if front:
        r=random.Random(5)
        for i in range(500):
            x=r.uniform(-700,2200);y=floor(x)+r.uniform(3,1)**2*r.uniform(1,45);s=r.uniform(1,5);c.drawOval(skia.Rect(x,y,x+s*3,y+s),P(r.choice([0xFF8D866B,0xFF3E3C31,0xFF57523F]),.6))
        for i in range(60):
            x=r.uniform(1480,2300);y=floor(x)+r.uniform(0,60);s=r.uniform(3,10);c.save();c.translate(x,y);c.rotate(r.uniform(-60,60));c.drawRect(skia.Rect(-s,-s*.3,s,s*.3),P(0xFF6B3A20));c.restore()
def liner(c,x,y,s,part=0,lit=1,rot=0):
    """whole ship in 1912, 882 units long, waterline at y=0. part 1 bow, 2 stern."""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    J=[(520,-200),(532,-60),(514,-30),(530,0),(516,30),(524,60)]
    if part==1:c.clipPath(poly([(-50,-200)]+J+[(-50,60)]),True)
    if part==2:c.clipPath(poly([(1000,-200)]+J+[(1000,60)]),True)
    q=skia.Path();q.moveTo(-4,-44);q.cubicTo(200,-32,600,-32,872,-42);q.cubicTo(884,-30,872,-18,856,-8);q.lineTo(846,34);q.lineTo(16,34);q.close();c.drawPath(q,P(0xFF0E1014))
    c.save();c.clipPath(q,True);c.drawRect(skia.Rect(-10,10,890,40),P(0xFF6A1F1A));c.drawRect(skia.Rect(-10,-50,890,-34),P(0xFFDAD5C4));c.restore()
    for x0,x1,y0,y1 in((150,700,-50,-36),(160,690,-62,-50),(190,650,-73,-62),(770,850,-50,-38)):c.drawRect(skia.Rect(x0,y0,x1,y1),P(0xFFE8E3D3))
    for yy,x0,x1 in((-44,156,696),(-57,166,686),(-69,196,646)):
        for xx in range(x0,x1,9):c.drawRect(skia.Rect(xx,yy,xx+4,yy+4),P(0xFFFFD77A if lit else 0xFF1C1A18))
    for yy in(-26,-16):
        for xx in range(30,850,11):c.drawCircle(xx,yy,1.5,P(0xFFFFD77A if lit else 0xFF2A2724))
    for i in range(0 if part else 4):
        xx=238+i*108;c.drawPath(poly([(xx,-73),(xx+30,-73),(xx+22,-132),(xx-8,-132)]),P(0xFFC98A3C));c.drawPath(poly([(xx-5.5,-118),(xx+24,-118),(xx+22,-132),(xx-8,-132)]),P(0xFF15151A))
    for xx in(110,752):c.drawLine(xx,-40,xx-10,-165,P(0xFFB98A4E,1,2.4))
    c.restore()
