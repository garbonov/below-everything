import sys,json
from ship import *
W,H=1920,1080
T,Q=json.load(open('t.json'));A=lambda s,i=0:Q[s]['L'][i][0];B=lambda s,i=0:Q[s]['L'][i][1]
INK,RU,PAP,GR=0xFF1B2A33,0xFFB4431A,0xFFF0E7D3,0xFF2F7F6E
def ink(c,s,x,y,z,co=INK,a=1,f=None,al=0):
    if a<=0:return
    q=skia.Font(f or TFB,z);q.setSubpixel(True);c.drawString(s,x-q.measureText(s)*al,y,q,P(co,a))
def paper(c):
    c.drawRect(skia.Rect(0,0,W,H),P(PAP))
    for x in range(0,W,60):c.drawLine(x,0,x,H,P(0xFF8C7F60,.13,1))
    for y in range(0,H,60):c.drawLine(0,y,W,y,P(0xFF8C7F60,.13,1))
SNOW=[(random.Random(i).uniform(0,2400),random.Random(i+900).uniform(0,1400),random.Random(i+99).uniform(.3,1)) for i in range(130)]
def sea(c,t,a=0xFF0B3440,b=0xFF020B10):c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[b,a])))
def snow(c,t,cx=0,cy=0,z=1):
    for i,(x,y,k) in enumerate(SNOW):
        xx=(x-cx*z*k*.5+t*9*k)%2400-200;yy=(y-cy*z*k*.5+t*14*k)%1400-150;c.drawCircle(xx,yy,1+2.2*k,P(0xFFD9ECEA,.13+.3*k))
def dark(c,x,y,r,a=.93):c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),r,[0x00020A0E,skia.Color(2,10,14,int(90*a)),skia.Color(2,10,14,int(255*a))],[0,.55,1])))
def track(t,K):
    """K=[(time,cx,cy,zoom)]: eased camera moves between keys."""
    if t<=K[0][0]:return K[0][1:]
    for p,q in zip(K,K[1:]):
        if t<q[0]:
            k=ease((t-p[0])/(q[0]-p[0]));z=p[3]*(q[3]/p[3])**k;f=k if abs(q[3]-p[3])<.01*p[3] else (1/p[3]-1/z)/(1/p[3]-1/q[3]);return p[1]+(q[1]-p[1])*f,p[2]+(q[2]-p[2])*f,z
    return K[-1][1:]
def wreck(c,t,cam,light=(960,540,1150),la=.93,before=None,after=None,D=0,**kw):
    cx,cy,z=cam;cx+=math.sin(t*.21)*7/z;cy+=math.sin(t*.27)*5/z;sea(c,t)
    c.save();c.translate(960,540);c.scale(z,z);c.translate(-cx,-cy);mud(c,False)
    if before:before(c)
    ship(c,t,D=D,**kw);mound(c,D);mud(c)
    if after:after(c)
    c.restore();snow(c,t,cx,cy,z);dark(c,*light,la)
def rov(c,x,y,s,t):
    y+=math.sin(t*1.1)*5*s;c.save();c.translate(x,y);c.scale(s,s);c.drawLine(0,-30,40,-900,P(0xFFE7B33C,.6,2))
    c.drawRoundRect(skia.Rect(-46,-34,46,-8),8,8,P(0xFFF2C230));c.drawRect(skia.Rect(-42,-8,42,24),P(0xFF2B3640));
    for x0 in(-30,0,30):c.drawRect(skia.Rect(x0-4,-8,x0+4,24),P(0xFF55646F))
    c.drawCircle(50,8,8,P(0xFFFFF3C4));glow(c,50,8,70,0xFFFFF0B8,.6);c.drawRect(skia.Rect(-46,24,46,30),P(0xFF15191D));c.restore()
def minisub(c,x,y,s,t):
    y+=math.sin(t*.9)*6*s;c.save();c.translate(x,y);c.scale(s,s);c.drawRoundRect(skia.Rect(-70,-30,66,30),30,30,P(0xFFF1F3EF));c.drawRoundRect(skia.Rect(-18,-56,16,-26),7,7,P(0xFFD9482B));c.drawPath(poly([(-60,-10),(-96,-26),(-96,26),(-60,10)]),P(0xFFC7CCC8))
    c.drawCircle(42,2,14,P(0xFF243038));c.drawCircle(42,2,10,P(0xFFFFE9A8));c.drawRect(skia.Rect(-46,30,40,38),P(0xFF59646A));glow(c,74,10,90,0xFFFFF0B8,.55);c.restore()
def beam(c,x,y,l,ang,w=.32,a=.3):
    q=poly([(x,y),(x+l*math.cos(ang-w),y+l*math.sin(ang-w)),(x+l*math.cos(ang+w),y+l*math.sin(ang+w))]);c.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),l,[skia.Color(255,244,205,int(255*a)),skia.Color(255,244,205,0)])))
def dust(c,t,x,y,n=70,l=900,a=1,s=1,dy=-.12):
    for i in range(n):
        k=(t*.07+i*.618)%1;c.drawCircle(x+k*l+math.sin(i*7.1)*30*s,y+dy*k*l+math.sin(i*3.3+t*.4)*60*s*(k+.2),(1.5+4*((i*.37)%1))*s*(1+k),P(0xFFE0662A,a*.75*math.sin(math.pi*k)))
# ---------- shots: f(c,t)
def s0(c,t):
    a,b,d=A(0,1),A(0,2),A(0,3);cam=track(t,[(0,150,40,2.9),(a-.5,110,30,3.2),(a+1.8,40,-4,10.5),(b-.4,36,-5,11.2),(b+2.6,720,40,1.18),(d+4,760,50,1.12)])
    g=.35+.65*ease((t-a)/3.4);wreck(c,t,cam,coral=g,light=(960,560,1250),after=lambda c:dust(c,t,140,70,90,700))
    o=1-ease((t-a+.3)/.4);tx(c,'DISAPPEARING',110,930,104,WHITE,o)
    o=ease((t-a-.5)/.5)*(1-ease((t-b+.2)/.4));tx(c,'AND GROWING',110,930,104,Y,o)
    o=ramp(t,d+.5,.7);tx(c,'What is it turning into?',960,180,92,WHITE,o,al=.5)
def s1a(c,t):
    u=t-A(1);c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[0xFF050A18,0xFF14283F])))
    r=random.Random(2)
    for i in range(190):
        y=r.uniform(0,690);c.drawCircle(r.uniform(0,W),y,r.uniform(.8,2.6),P(WHITE,r.uniform(.3,.9)*(.8+.2*math.sin(t*2+i))))
    c.drawRect(skia.Rect(0,740,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,740),(0,H)],[0xFF0E2030,0xFF03080F])))
    x=480-u*5;liner(c,x,752,1.15);c.save();c.clipRect(skia.Rect(0,752,W,H));c.drawRect(skia.Rect(0,752,W,H),P(0xFF0A1A28,1))
    for i in range(70):
        y=762+r.uniform(0,1)**1.6*290;xx=x+r.uniform(150,860)*1.15;w=r.uniform(8,40);c.drawRect(skia.Rect(xx-w,y+math.sin(t*1.5+i)*2,xx+w,y+2.5),P(0xFFFFD77A,.5*(1-(y-752)/330)))
    c.restore();tx(c,'15 April 1912',110,180,92,WHITE,ramp(u,.5));tx(c,'North Atlantic',112,240,42,SOFT,ramp(u,1),TFM)
    tx(c,'More than 1,500 lives lost',110,980,54,SOFT,ramp(t,A(1)+5.2),TFM)
def s1b(c,t):
    u=t-A(1,1);c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,60),(0,H)],[0xFF0F4A63,0xFF02080D])));c.drawRect(skia.Rect(0,0,W,70),P(0xFF0A1726))
    k=cl(u/6.2);k=k*k*(3-2*k);c.drawLine(1560,70,1560,965,P(WHITE,.55,4))
    for m in range(0,3801,500):y=70+m/3800*895;c.drawLine(1546,y,1574,y,P(WHITE,.7,4));tx(c,f'{m:,} m',1596,y+11,30,SOFT,.85,TFM)
    d=3800*k;y=70+d/3800*895;c.drawCircle(1560,y,12,P(Y));q=skia.Path();q.moveTo(0,970);q.cubicTo(500,950,1200,990,W,962);q.lineTo(W,H);q.lineTo(0,H);q.close();c.drawPath(q,P(0xFF4F4C3E))
    liner(c,180-60*k,y-16,.62,1,0,-9+7*k);liner(c,360+190*k,y-16-26*math.sin(k*math.pi),.62,2,0,16*math.sin(k*math.pi)+2*k)
    a=ramp(t,B(1,1)-2.9);tx(c,'3,800 m',1230,800,104,Y,a,al=.5);tx(c,'more than 2 miles',1230,856,40,SOFT,a,TFM,.5)
def s1c(c,t):
    a,b=A(1,2),A(1,3);e=B(1,3);yr=1912+73*ease((t-b-1.5)/(e-b-1.8));g=(yr-1912)/73
    wreck(c,t,track(t,[(a,640,40,1.5),(e+1,720,50,1.15)]),light=(960,600,1000),la=.97-.1*g,rust=.35+.65*g,R=g)
    o=ramp(t,a+2.2)*(1-ease((t-b)/.5));tx(c,'about 1 °C',110,200,104,CY,o);tx(c,'and no sunlight, ever',112,260,42,SOFT,o,TFM)
    o=ramp(t,b+1);tx(c,str(int(yr)),110,210,130,WHITE,o);tx(c,'nobody has seen the wreck',114,266,40,SOFT,o,TFM)
def s2a(c,t):
    u=t-A(2);k=(t-A(2))/(B(2,1)-A(2)+1);c.drawRect(skia.Rect(0,0,W,H),P(0xFF14110E));c.drawRoundRect(skia.Rect(230,60,1690,1000),70,70,P(0xFF2A2622));R=skia.Rect(290,110,1630,950);rr=skia.Path();rr.addRoundRect(R,50,50);c.save();c.clipPath(rr,True)
    c.drawRect(R,P(0xFF55605C));r=random.Random(4);sx=-u*120
    for i in range(300):
        x=(r.uniform(0,2600)+sx)%2600-100+150;y=r.uniform(110,950);s=r.uniform(2,11);c.drawOval(skia.Rect(x,y,x+s*3,y+s),P(r.choice([0xFF404A46,0xFF7E8A84,0xFF2F3734]),.6))
    bx=2050-ease((t-A(2,1)+2.2)/3.2)*1090;c.save();c.translate(bx,540);c.scale(7.2,7.2);c.drawOval(skia.Rect(-42,26,48,46),P(0xFF1B201E,.6));boiler(c,0,0);c.restore()
    c.drawRect(R,P(0xFF7E8C85,1).__class__(Color=0xFF8C9A94,BlendMode=skia.BlendMode.kSaturation)) 
    c.drawRect(R,skia.Paint(Shader=skia.GradientShader.MakeRadial((960,530),800,[0x00000000,0xD0000000])))
    for y in range(110,950,6):c.drawLine(290,y,1630,y,P(0xFF000000,.22,2))
    g=random.Random(int(t*15))
    for i in range(260):x=g.uniform(290,1630);y=g.uniform(110,950);c.drawRect(skia.Rect(x,y,x+g.uniform(2,10),y+2),P(WHITE,g.uniform(.1,.4)))
    tx(c,'1 SEPTEMBER 1985',350,190,42,WHITE,.9);o=ramp(t,A(2,1)+.8);tx(c,'A boiler of the Titanic',960,890,62,Y,o,al=.5);c.restore()
def s2b(c,t):
    a=A(2,2);u=t-a;k=ease(u/5.5)
    def af(c):x,y=-330+190*k,-40+20*k;beam(c,x+45,y+5,520,.18);minisub(c,x,y,.62,t)
    wreck(c,t,track(t,[(a-.5,-60,50,2.2),(a+6.5,150,45,1.85)]),light=(900,560,1150),after=af);tx(c,'1986',110,200,120,WHITE,ramp(u,.3));tx(c,'first dives in a crewed submarine',114,258,40,SOFT,ramp(u,.7),TFM)
def bench(c,x,y,s,w,t=0,fe=0xFF2B3238):
    c.save();c.translate(x,y);c.scale(s,s)
    def slat(x0,y0,x1,y1,i):
        k=cl(w*1.5-i*.06)
        if k<=0:return
        c.save();c.clipRect(skia.Rect(x0,y0,x0+(x1-x0)*k,y1));c.drawRoundRect(skia.Rect(x0,y0,x1,y1),3,3,P(0xFFC08A4A));c.drawLine(x0+8,(y0+y1)/2,x1-20,(y0+y1)/2+1,P(0xFF8E5F2C,1,1.6));c.restore()
        if k<1:
            for j in range(3):c.drawCircle(x0+(x1-x0)*k+j*4,(y0+y1)/2+math.sin(t*5+j+i)*4,4.5,P(0xFFF3D9C4))
    if w<=0:
        for x0,x1,y0,h in [(-150,150,-118+i*22,16) for i in range(4)]+[(-156,156,-18+i*13,10) for i in range(3)]:
            xx=x0
            while xx<x1:
                for yy in(y0,y0+h):c.drawLine(xx,yy,xx+7,yy,P(fe,.35,1.2))
                xx+=14
    c.drawLine(-120,20,120,20,P(fe,1,6));c.drawLine(-120,-112,120,-112,P(fe,1,5))
    for i in range(4):slat(-150,-118+i*22,150,-102+i*22,i)
    for i in range(3):slat(-156,-18+i*13,156,-8+i*13,i+4)
    for z in(-120,0,120):
        q=skia.Path();q.moveTo(z-4,-126);q.cubicTo(z+6,-60,z-10,-30,z,20);q.cubicTo(z+10,50,z-20,60,z-16,84);c.drawPath(q,P(fe,1,9));c.drawLine(z,10,z+18,84,P(fe,1,8));c.drawLine(z-26,84,z+28,84,P(fe,1,9))
    c.restore()
def stairs(c,x,y,s,w,t):
    c.save();c.translate(x,y);c.scale(s,s);c.drawRect(skia.Rect(-170,-170,170,90),P(0xFF0F1619))
    for z in(-150,-60,60,150):c.drawLine(z,-170,z,90,P(0xFF7A4A2A,1,7))
    c.drawLine(-170,-170,170,-170,P(0xFF7A4A2A,1,10));c.drawLine(-170,90,170,90,P(0xFF7A4A2A,1,10))
    for i in range(11):
        k=cl(w*1.5-((i*.37)%1)*.5)
        if k>0:y0=78-i*20;v=118-i*6;c.drawRect(skia.Rect(-v,y0,v,y0+13),P(0xFFC08A4A,k));c.drawRect(skia.Rect(-v,y0+13,v,y0+20),P(0xFF8E5F2C,k))
    for z in(-1,1):c.drawLine(z*124,70,z*66,-140,P(0xFF8E5F2C,cl(w*1.6-.4),9))
    c.restore()
def wheelh(c,x,y,s,w,t):
    c.save();c.translate(x,y);c.scale(s,s);k=cl(w*1.3)
    c.drawRect(skia.Rect(-170,-150,170,90),P(0xFFC08A4A,k))
    for i in range(9):c.drawLine(-170+i*42,-150,-170+i*42,90,P(0xFF8E5F2C,k,3))
    for z in(-110,0,110):c.drawRect(skia.Rect(z-38,-120,z+38,-50),P(0xFF1C2C34,k))
    for i in range(7):
        kk=cl(w*1.6-i*.1);c.drawCircle(0,-10,54,P(0xFF8E5F2C,kk/3,9))
    for i in range(8):b=i*math.pi/4+.2;c.drawLine(0,-10,70*math.cos(b),-10+70*math.sin(b),P(0xFF8E5F2C,k,7))
    c.drawRoundRect(skia.Rect(-20,-26,20,84),8,8,P(0xFF9C7A35));c.drawCircle(0,-12,20,P(0xFFC9A24A));c.drawRect(skia.Rect(-44,80,44,92),P(0xFF7E6128));c.restore()
def s2c(c,t):
    a=A(2,3);paper(c);e=B(2,3);ink(c,'What was made of wood',960,170,70,al=.5)
    for i,(f,n) in enumerate(((stairs,'the staircase'),(wheelh,'the wheelhouse'),(bench,'deck bench seats'))):
        k=ramp(t,a+.2+i*.9,.6);x=390+i*570;w=1-ease((t-a-2.6-i*1.0)/3.6);c.save();c.translate(0,(1-k)*60);c.drawRoundRect(skia.Rect(x-245,270,x+245,810),18,18,P(0xFFFFFBF0,k));c.drawRoundRect(skia.Rect(x-245,270,x+245,810),18,18,P(INK,k,4))
        if k>.05:f(c,x,580,1.28,w,t)
        ink(c,n,x,780,38,INK,k,al=.5);c.restore()
    ink(c,'eaten',960,930,90,RU,ramp(t,e-2.6),al=.5)
def s2d(c,t):
    a=A(2,4);wreck(c,t,track(t,[(a-.5,300,50,3.4),(a+7,420,44,5.2)]),light=(960,540,1200));tx(c,'rusticles',960,930,120,Y,ramp(t,B(2,4)-1.3),al=.5)
def s3a(c,t):
    paper(c);u=t-A(3);bench(c,960,560,3.1,0);ink(c,'Titanic: only the iron frame is left',960,960,54,al=.5,a=ramp(u,.6))
def ice(c,t):
    c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[0xFF0E3C5C,0xFF08202F])))
    for i in range(7):x=i*330-100;c.drawPath(poly([(x,0),(x+360,0),(x+230,70+40*math.sin(i*2)),(x+90,50+30*math.cos(i))]),P(0xFFCFEBF5,.5))
def s3b(c,t):
    a=A(3,1);u=t-a;ice(c,t);q=skia.Path();q.moveTo(0,800);q.cubicTo(600,770,1300,830,W,790);q.lineTo(W,H);q.lineTo(0,H);q.close();c.drawPath(q,P(0xFF53625F))
    for i in range(3):
        y=600+i*64;c.drawRoundRect(skia.Rect(520-i*40,y,1400+i*30,y+56),8,8,P(0xFFC8935A));
        for j in range(4):c.drawLine(560-i*40+j*200,y+14+j*9,720+j*190,y+17+j*8,P(0xFF94632F,1,3))
        for xx in(560,1360):c.drawCircle(xx,y+28,8,P(0xFF55646F))
    for i in range(4):brittle(c,250+i*470,880+20*math.sin(i*3),2.4,t)
    snow(c,t);m=14*ease((u-1.5)/4.5);tx(c,f'{int(round(m))} months',960,330,130,WHITE,ramp(u,.8),al=.5);tx(c,'no holes',960,430,70,CY,ramp(t,B(3,1)-2),al=.5)
def endur(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);q=skia.Path();q.moveTo(-330,-86);q.cubicTo(-200,-52,160,-52,330,-104);q.cubicTo(322,-30,290,40,250,70);q.lineTo(-270,70);q.cubicTo(-310,40,-326,-20,-330,-86);q.close();c.drawPath(q,P(0xFF7B5532));c.save();c.clipPath(q,True)
    for i in range(12):
        z=skia.Path();z.moveTo(-340,-70+i*14);z.cubicTo(-200,-38+i*13,160,-38+i*13,340,-90+i*15);c.drawPath(z,P(0xFF3F2A18,.8,2))
    for i in range(14):c.drawLine(-300+i*46+(i%3)*9,-90,-296+i*46,80,P(0xFF3F2A18,.35,1.5))
    c.restore();z=skia.Path();z.moveTo(-330,-88);z.cubicTo(-200,-54,160,-54,332,-106);c.drawPath(z,P(0xFFB98A55,1,8))
    for i in range(22):
        xx=-310+i*29;yy=-84+30*math.sin(math.pi*(i+1)/23);c.drawLine(xx,yy,xx,yy-22,P(0xFFB98A55,1,4))
    c.drawRect(skia.Rect(-210,-96,-120,-58),P(0xFF9A6E40));c.drawLine(-60,-60,90,-132,P(0xFF9A7448,1,10));c.drawLine(120,-70,-90,-110,P(0xFF9A7448,1,8));c.drawLine(330,-104,440,-150,P(0xFF9A7448,1,9));c.drawRoundRect(skia.Rect(40,-92,84,-54),6,6,P(0xFF2A2420));c.restore()
def s3c(c,t):
    a=A(3,2);u=t-a;c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[0xFF04121D,0xFF10405A])))
    q=skia.Path();q.moveTo(0,800);q.cubicTo(600,780,1300,830,W,800);q.lineTo(W,H);q.lineTo(0,H);q.close();z=1.45+.02*u;endur(c,1010-u*4,715,z);c.drawPath(q,P(0xFF6F8288))
    r=random.Random(8)
    for i in range(7):x=500+i*150;yy=800+(i%3)*8-4;c.drawCircle(x,yy-8,9,P(0xFFF0B8A8));[c.drawLine(x,yy-8,x+18*math.cos(b),yy-8-18*abs(math.sin(b)),P(0xFFF0B8A8,1,3)) for b in(0.2,.9,1.6,2.3,3)]
    snow(c,t);dark(c,1000,620,1250,.9);tx(c,'Endurance',110,190,104,WHITE,ramp(u,1.5));tx(c,'lost 1915, found 2022',114,250,44,SOFT,ramp(u,3),TFM);tx(c,'3,008 m down',110,980,64,CY,ramp(t,A(3,3)+.3));tx(c,'timbers still holding together',1810,980,44,SOFT,ramp(t,A(3,3)+2.2),TFM,1)
def s3d(c,t):
    u=t-A(3,4);c.save();c.clipRect(skia.Rect(0,0,957,H));sea(c,t,0xFF16363A);c.drawRect(skia.Rect(0,790,960,H),P(0xFF5A5644));bench(c,480,620,2.1,0,0,0xFF9FB0B4);c.restore()
    c.save();c.clipRect(skia.Rect(963,0,W,H));ice(c,t);c.drawRect(skia.Rect(960,790,W,H),P(0xFF53625F));endur(c,1450,720,1.02);c.restore();c.drawRect(skia.Rect(956,0,964,H),P(WHITE))
    tx(c,'wood eaters',480,920,60,Y,ramp(t,A(3,4)+3.6),al=.5);tx(c,'no wood eaters found',1440,920,60,CY,ramp(t,A(3,4)+4.1),al=.5);tx(c,'Titanic',480,180,72,WHITE,ramp(u,.2),al=.5);tx(c,'Antarctica',1440,180,72,WHITE,ramp(u,.5),al=.5)
def cone(x,y,w,l):
    q=skia.Path();q.moveTo(x-w,y)
    q.cubicTo(x-w*1.12,y+l*.25,x-w*.62,y+l*.35,x-w*.66,y+l*.5);q.cubicTo(x-w*.7,y+l*.68,x-w*.2,y+l*.8,x,y+l);q.cubicTo(x+w*.3,y+l*.82,x+w*.62,y+l*.7,x+w*.6,y+l*.5);q.cubicTo(x+w*.56,y+l*.36,x+w*1.1,y+l*.26,x+w,y);q.close();return q
def rbg(c,t):sea(c,t,0xFF123F48,0xFF06181E);snow(c,t);c.drawRect(skia.Rect(0,0,W,120),P(0xFF4A2A1B));[c.drawCircle(60+i*120,70,13,P(0xFF7A4526)) for i in range(17)]
CH=[random.Random(i*5+1) for i in range(9)];CHP=[[(-.6+.3*q)+.07*math.sin(j*1.1+q*2)+.04*math.sin(j*2.3+q) for j in range(12)] for q in range(5)]
def rcut(c,t,x,y,w,l,cut):
    q=cone(x,y,w,l);c.drawPath(q,P(0xFF9C4416));c.save();c.clipPath(q,True)
    for i in range(26):c.drawLine(x-w+i*w/12,y,x-w*.5+i*w/25,y+l,P(0xFFD9822B if i%3 else 0xFF6B2C10,.55,7+5*(i%4)))
    if cut>0:
        c.drawPath(cone(x,y-10,w*.86*cut,l*.93),P(0xFF3A170A))
        c.drawPath(cone(x,y-10,w*.86*cut,l*.93),P(0xFFE9A04A,1,8));c.clipPath(cone(x,y-10,w*.84*cut,l*.92),True)
        for k,(f) in enumerate((.78,.58,.38)):c.drawPath(cone(x,y-10,w*f*cut,l*(.5+f*.5)),P(0xFFC46A24,.9,6))
        r=random.Random(6)
        for i in range(34):
            yy=y+r.uniform(.04,.8)*l;xx=x+r.uniform(-.75,.75)*w*(1-(yy-y)/l);s=r.uniform(10,30);c.drawOval(skia.Rect(xx-s,yy-s*.7,xx+s,yy+s*.7),P(0xFF0E2E38));c.drawOval(skia.Rect(xx-s,yy-s*.7,xx+s,yy+s*.7),P(0xFFC46A24,1,3))
        for ch in CHP:
            pts=[(x+v*w*(1-.8*j/11),y+j*l/12) for j,v in enumerate(ch)];z=skia.Path();z.moveTo(*pts[0]);[z.lineTo(*p) for p in pts[1:]];pp=P(0xFF0E2E38,1,13);c.drawPath(z,pp);c.drawPath(z,P(0xFF2A7E8E,.8,7))
            for m in range(4):
                f=((t*.1+m/4+abs(ch[0]))%1)*10.99;j=int(f);g=f-j;c.drawCircle(pts[j][0]+(pts[j+1][0]-pts[j][0])*g,pts[j][1]+(pts[j+1][1]-pts[j][1])*g,6,P(0xFF9CF3FF))
    c.restore()
def mic(c,x,y,s,kind,t,k,co=None):
    c.save();c.translate(x,y);c.rotate(k*360+math.sin(t*1.3+k*9)*12);c.scale(s,s)
    if kind==0:
        for i in range(3):q=skia.Path();q.moveTo(-26,i*6-6);q.cubicTo(-44,i*6-16+math.sin(t*8+i)*6,-58,i*6+6,-76,i*6-6+math.sin(t*8+i+1)*8);c.drawPath(q,P(0xFFF7D9A8,.9,2.2))
        c.drawRoundRect(skia.Rect(-28,-12,28,12),12,12,P(co or 0xFFF2A93B));c.drawRoundRect(skia.Rect(-20,-8,14,-3),3,3,P(WHITE,.45))
    elif kind==1:
        for i in range(5):c.drawCircle(i*15-30,math.sin(i+t)*3,10,P(co or 0xFF5FC9B8));c.drawCircle(i*15-33,math.sin(i+t)*3-3,3,P(WHITE,.5))
    elif kind==2:
        q=skia.Path();q.moveTo(-40,0);[q.quadTo(-40+i*16+8,(-14 if i%2 else 14),-40+i*16+16,0) for i in range(5)];c.drawPath(q,P(co or 0xFFE8687C,1,8))
    else:
        for b in(-.5,.1,.7):q=skia.Path();q.moveTo(-50,0);q.cubicTo(-10,b*10,10,b*40,56,b*56);c.drawPath(q,P(co or 0xFFD8CFF0,1,6));c.drawCircle(56,b*56,7,P(co or 0xFFB6A6E6))
    c.restore()
def s4a(c,t):a=A(4);wreck(c,t,track(t,[(a-.6,500,60,1.6),(B(4)+.6,560,66,15)]),light=(960,540,1150))
def s4b(c,t):
    a=A(4,1);rbg(c,t);rcut(c,t,960,110,330,880,ease((t-a-2.4)/1.4));u=t-a
    for i,x in enumerate((230,500)):rcut(c,t,x,110,115,520-i*120,0)
    e=B(4,1)
    for s,y,o,x2 in(('channels',380,e-4.9,1090),('chambers',540,e-3.9,1120),('flowing water',700,e-2.7,1040)):
        k=ramp(t,o);c.drawLine(x2,y-14,1300,y-14,P(WHITE,k*.9,3));tx(c,s,1320,y,50,WHITE,k)
def s4c(c,t):
    a=A(4,2);u=t-a;rbg(c,t);c.drawRect(skia.Rect(0,0,W,H),P(0xFF2A0F06,.82));r=random.Random(3)
    for i in range(34):
        x=110+(i%9)*212+r.uniform(-45,45)+math.sin(t*.4+i)*16;y=370+(i//9)*185+r.uniform(-35,35);mic(c,x,y,r.uniform(.8,1.7),i%4,t,r.random())
    c.save();c.drawRoundRect(skia.Rect(310,120,1610,250),20,20,P(0xFF140805,.9));k=ease((u-.5)/1);c.drawRoundRect(skia.Rect(325,135,325+1270*.35*k+1,235),12,12,P(0xFFD9822B));tx(c,'up to a third: iron',350,202,42,WHITE,ramp(u,.9));o=ramp(t,a+3);tx(c,'bacteria and fungi live throughout',835,202,38,SOFT,o,TFM);c.restore()
def s4d(c,t):
    a=A(4,3);u=t-a;rbg(c,t);e=B(4,3)-1.5;k=cl((t-e)/2.2)
    for i,x in enumerate((250,560)):rcut(c,t,x,110,130,520+i*90,0)
    hx=1500-ease((t-a)/(e-a))*395 if k==0 else 1105+k*60
    if k==0:rcut(c,t,960,110,210,760,0)
    else:
        r=random.Random(9)
        for i in range(520):
            f=r.uniform(0,1);x=960+r.uniform(-1,1)*200*(1-f*.9);y=110+f*740;v=r.uniform(.3,1);c.drawCircle(x-k*r.uniform(-60,330)*v,y+k*k*260*v+k*r.uniform(-50,50),r.uniform(3,13)*(1-.45*k),P(r.choice([0xFFC9521C,0xFF9C3A12,0xFFE57A33]),1-.55*k))
    c.drawLine(hx+12,520,W+50,470,P(0xFF8D9AA3,1,38));c.drawCircle(hx+30,519,30,P(0xFF55646F));[c.drawLine(hx+20,519+z*18,hx-22,519+z*5,P(0xFFC3CED4,1,13)) for z in(-1,1)]
def s4e(c,t):
    a=A(4,4);u=t-a;e=B(4,4);rbg(c,t);gr=ease(u/4.2);fall=cl((t-e+2.6)/1.5);new=ease((t-e+.9)/1.6)
    c.drawLine(420,120,420,900,P(WHITE,.8,4))
    for i in range(14):c.drawLine(400,120+i*60,420,120+i*60,P(WHITE,.8,4))
    for i,x in enumerate((720,1010,1300)):
        l=180+gr*(430+60*i);f=cl(fall*1.4-i*.2)
        if f>0:rcut(c,t,x,110,70,160*new+4,0)
        if f<1:c.save();c.translate(0,f*f*1000);c.rotate(f*14*(1-i),x,400);rcut(c,t,x,110,110,l,0);c.restore()
    o=ramp(t,a+2.2);tx(c,'up to 14 mm a year',960,1000,70,Y,o,al=.5)
def s4f(c,t):
    a=A(4,5);u=t-a;paper(c);k=ramp(u,.2);x=420;c.save();c.translate(x,540);c.rotate(8);q=skia.Path();q.addRoundRect(skia.Rect(-95,-330,95,330),90,90);c.save();c.clipPath(q,True);c.drawRect(skia.Rect(-100,-120,100,340),P(0xFFF3C79A));r=random.Random(2)
    for i in range(60):z=r.uniform(12,44);xx=r.uniform(-80,80);yy=330-r.uniform(0,1)**2*260;c.drawOval(skia.Rect(xx-z,yy-z*.5,xx+z,yy+z*.5),P(r.choice([0xFFB4431A,0xFF8A3212,0xFFD9762F])))
    c.restore();c.drawPath(q,P(INK,1,9));c.drawRoundRect(skia.Rect(-112,-356,112,-270),14,14,P(INK));c.restore()
    ink(c,'1991',700,260,96,INK,ramp(u,.5));ink(c,'sample collected',940,256,44,INK,ramp(u,.8),TFM)
    o=ramp(t,a+4.2);c.drawLine(500,760,955,690,P(INK,o,5));c.drawCircle(1180,590,250,P(0xFF2A1109,o));c.drawCircle(1180,590,250,P(INK,o,12));
    if o>0:
        for i,(xx,yy) in enumerate(((1100,520),(1270,560),(1160,680),(1290,710),(1060,640))):mic(c,xx+math.sin(t+i)*8,yy,1.6*o,0,t,i*.19)
    o=ramp(t,B(4,5)-4.3);ink(c,'2010',1480,500,96,RU,o);ink(c,'Halomonas',1480,590,54,INK,ramp(t,B(4,5)-1.9));ink(c,'titanicae',1480,655,54,INK,ramp(t,B(4,5)-1.4))
def s4g(c,t):
    a=A(4,6);u=t-a;e=B(4,6);c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((960,540),1200,[0xFF5A2410,0xFF180803])))
    k=ease((t-a-5)/3.5);r=random.Random(12);z=2.6-1.5*k;c.save();c.translate(960,540);c.scale(z,z)
    for i in range(150):
        x=r.uniform(-900,900);y=r.uniform(-520,520);s=r.uniform(.5,1);d=math.hypot(x,y)
        if d<90:continue
        o=cl(k*2.2-d/900);
        if o>0:mic(c,x+math.sin(t*.7+i)*9,y,s*o,i%4 if i%4 else (1+i%3),t,r.random())
    mic(c,0,0,1.3,0,t,.02);c.restore();o=1-ease((t-a-4.6)/.5);tx(c,'Halomonas titanicae',960,820,64,Y,o*ramp(u,.3),al=.5);c.drawRect(skia.Rect(0,880,W,H),P(0xFF180803,.85*ramp(t,e-3.6)));tx(c,'a whole city of microbes',960,980,84,WHITE,ramp(t,e-3.4),al=.5)
def s5a(c,t):
    a,b,d=A(5),A(5,1),A(5,2);f=cl((t-d-2.3)/2.6);m=b+(B(5,1)-b)*.48
    cam=track(t,[(a-.5,260,30,2.0),(B(5)+.2,46,2,8.6),(d+1.9,40,4,8.6),(d+4.9,40,78,4.4)])
    wreck(c,t,cam,fall=f,light=(960,540,1150),after=lambda c:dust(c,t,20,140-60*(1-f),30,160,f*(f<1),.25))
    y='2010' if t<m else '2022' if t<d-.2 else '2024';o=ramp(t,b,.4);tx(c,y,110,220,150,WHITE if y!='2024' else Y,o);tx(c,'standing' if y!='2024' else 'fallen',116,290,56,CY if y!='2024' else Y,o if y!='2024' else ramp(t,d+2.6))
    o=ramp(t,d+4.2);tx(c,'about 15 ft (4.5 m) of railing',960,990,64,WHITE,o,al=.5)
def tub(c,x,y,s,a=1,deb=0):
    c.save();c.translate(x,y);c.scale(s,s);q=skia.Path();q.moveTo(-210,-80);q.lineTo(210,-80);q.cubicTo(216,40,170,90,110,92);q.lineTo(-130,92);q.cubicTo(-200,80,-214,20,-210,-80);q.close()
    if deb:
        r=random.Random(4)
        for i in range(int(70*deb)):
            xx=r.uniform(-185,185);yy=-80-r.uniform(0,1)**1.5*85*(1-abs(xx)/230);z=r.uniform(12,34);c.save();c.translate(xx,yy);c.rotate(r.uniform(-50,50));c.drawRect(skia.Rect(-z,-z*.25,z,z*.25),P(r.choice([0xFF8A4A22,0xFFB4622C,0xFF5E3520,0xFF77725F])));c.restore()
    c.drawPath(q,P(0xFFF6F1E4,a));c.drawPath(q,P(INK,a,8));c.drawRoundRect(skia.Rect(-226,-94,226,-70),12,12,P(0xFFF6F1E4,a));c.drawRoundRect(skia.Rect(-226,-94,226,-70),12,12,P(INK,a,8));c.drawLine(-170,-94,-170,-210,P(0xFF9C7A35,a,12));c.drawLine(-170,-210,-120,-210,P(0xFF9C7A35,a,12));c.drawLine(-120,-210,-120,-186,P(0xFF9C7A35,a,12));[c.drawCircle(z,106,16,P(INK,a)) for z in(-130,110)];c.restore()
def s5b(c,t):
    a,b,d=A(5,3),A(5,4),A(5,5);paper(c);ink(c,"The captain's bathtub",960,160,72,al=.5);gone=ease((t-B(5,3)+1)/.7);back=ease((t-b-.9)/.8);sp=ease((t-d+.1)/.8)
    if sp>0:c.drawRect(skia.Rect(957,300,963,900),P(INK,sp))
    def side(x,k,deb,lab,co,o):
        if k<1:
            for i in range(20):b2=i*18;c.drawArc(skia.Rect(x-320,300,x+320,800),b2,9,False,P(INK,(1-k)*.35*max(gone,sp),5))
        if k>0:tub(c,x,580,1.5-.35*sp,k,deb)
        ink(c,lab[0],x,880,76,co,o,al=.5);ink(c,lab[1],x,940,40,INK,o,TFM,.5)
    if sp>0:side(960-460*sp,0,0,('Gone','2019 dive team'),RU,1);side(960+460*sp,1,1,('Still there','a later dive team'),GR,1)
    elif t<b:side(960,1-gone,0,('Gone','2019 dive team'),RU,ramp(t,B(5,3)-.5))
    else:side(960,back,ease((t-b-3)/1.4),('Still there','a later dive team'),GR,back)
X=lambda y:180+(y-2000)*(1560/430)
def axis(c,a=1,y=820):
    c.drawLine(X(2000),y,X(2430),y,P(INK,a,6))
    for yr in range(2000,2401,100):c.drawLine(X(yr),y-16,X(yr),y+16,P(INK,a,6));ink(c,str(yr),X(yr),y+66,42,INK,a,al=.5)
def est(c,y,y0,y1,co,l1,l2,k,a=1):
    if k<=0:return
    w=max(14,(X(y1)-X(y0))*k);c.drawRoundRect(skia.Rect(X(y0),y,X(y0)+w,y+56),10,10,P(co,a))
    for z in(y0,y1):
        yy=y+56
        while yy<820:c.drawLine(X(z),yy,X(z),min(820,yy+9),P(co,a*.5*k,3));yy+=18
    right=y0<2200;ink(c,l1,X(y1)+22 if right else X(y0)-22,y+26,38,co,a*k,al=0 if right else 1);ink(c,l2,X(y1)+22 if right else X(y0)-22,y+64,32,INK,a*k,TFM,0 if right else 1)
def s6(c,t):
    paper(c);a=A(6);ink(c,'How long is left?',120,170,84,a=ramp(t,a+.1));axis(c,ramp(t,a+.5));x=X(2027);c.drawLine(x,790,x,850,P(RU,ramp(t,a+1),8));ink(c,'now',x,1000-60,36,RU,ramp(t,a+1),al=.5)
    o=ramp(t,a+.9,.8)*(1-ease((t-A(6,4)-.3)/1))
    if o>0:
        c.saveLayerAlpha(None,int(255*o));c.save();c.translate(1120,640);c.scale(.42,.42);ship(c,t);c.restore();c.drawRect(skia.Rect(1090,724,1790,750),P(0xFFCDBF9C));c.restore()
    def who(y,nm,rl,t0,t1):o=ramp(t,t0)*(1-ease((t-t1)/.3));ink(c,nm,240,y+30,54,INK,o);ink(c,rl,240,y+78,36,INK,o,TFM)
    who(300,'Henrietta Mann','she helped name the bacterium',A(6,1)+1,A(6,1)+5.2);who(450,'Lori Johnston','microbial ecologist, six visits',A(6,3)+1,A(6,3)+5.7)
    k=ease((t-A(6,1)-5.5)/1.6);est(c,300,2032,2042,RU,'20 to 30 years','Henrietta Mann, 2012: “a heap of rust”',k);o=ramp(t,A(6,2)+1.8)
    ink(c,'and: the speed is unknown',X(2042)+760,326,34,GR,o,TFM)
    k=ease((t-A(6,3)-6)/1.4);est(c,450,2038,2068,0xFFD0812A,'20 to 50 years','Lori Johnston, 2018: until “unrecognizable”',k)
    k=ease((t-A(6,4)-2.6)/2.2);est(c,620,2276,2416,GR,'280 to 420 years','Cullimore and Johnston, from a 1996 survey',k)
    ink(c,'Both?',1740,170,84,RU,ramp(t,A(6,5)+.2),al=1)
def moto(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    for z in(-88,88):c.drawCircle(z,0,44,P(INK,1,13));c.drawCircle(z,0,9,P(INK))
    c.drawPath(poly([(-88,0),(-30,-52),(44,-52),(20,2)]),P(INK,1,9));c.drawLine(88,0,56,-88,P(INK,1,10));c.drawLine(56,-88,34,-98,P(INK,1,9));c.drawOval(skia.Rect(-14,-84,54,-44),P(RU));c.drawRoundRect(skia.Rect(-84,-72,-8,-54),9,9,P(INK));c.drawRoundRect(skia.Rect(-26,-38,28,6),8,8,P(0xFF77828A));c.drawLine(0,8,-104,12,P(0xFF77828A,1,9));c.restore()
def s7a(c,t):
    a,b,d=A(7),A(7,1),A(7,2);paper(c)
    o=1-ease((t-b+.2)/.5)
    if o>0:
        c.saveLayerAlpha(None,int(255*o));c.save();c.translate(330,520);c.scale(.84,.84);ship(c,t);c.restore();c.drawRect(skia.Rect(200,690,1720,900),P(0xFFCDBF9C));dust(c,t,500,560,60,1000,1,1)
        ink(c,'1996 survey of the bow',960,200,72,al=.5);ink(c,'How much iron is it losing?',960,990,54,RU,ramp(t,a+4),al=.5);c.restore()
    o=ease((t-b)/.5)*(1-ease((t-d+.2)/.5))
    if o>0:
        c.saveLayerAlpha(None,int(255*o));k=ease((t-b-5)/1.2);r=math.sin((t-b)*1.4)*2*(1-k*.6)+(1-k)*-9;cx,cy=960,330;c.drawLine(960,330,960,880,P(INK,1,14));c.drawRoundRect(skia.Rect(800,870,1120,900),10,10,P(INK));ends=[]
        for z in(-1,1):
            xx=cx+z*430*math.cos(math.radians(r));yy=cy+z*430*math.sin(math.radians(r));ends.append((xx,yy));c.drawLine(cx,cy,xx,yy,P(INK,1,14));[c.drawLine(xx,yy,xx+q,yy+300,P(INK,1,4)) for q in(-170,170)];c.drawRoundRect(skia.Rect(xx-190,yy+300,xx+190,yy+318),8,8,P(INK))
        x,y=ends[0];rr=random.Random(3);[c.drawCircle(x+rr.uniform(-1,1)*130*(1-i/95),y+292-i*1.5,rr.uniform(9,20),P(rr.choice([0xFFB4431A,0xFF8A3212,0xFFD9762F]))) for i in range(70)]
        x,y=ends[1]
        if k>0:moto(c,x,y+246-(1-k)*400,1.15)
        ink(c,'130 to 200 kg of iron',ends[0][0],780,50,RU,ramp(t,b+.4),al=.5);ink(c,'every day',ends[0][0],840,44,INK,ramp(t,b+2.6),TFM,.5);ink(c,'one motorcycle',ends[1][0],780,50,INK,ramp(t,b+6),al=.5);c.restore()
    o=ease((t-d)/.5)
    if o>0:
        e=B(7,2);ink(c,'20,000 tons of iron',960,330,100,INK,o,al=.5);k=ramp(t,d+2.9);c.drawLine(960-480*k,385,960+480*k,385,P(INK,k,9));ink(c,'0.13 to 0.20 tons a day',960,500,92,RU,k,al=.5);k=ramp(t,e-3.6);ink(c,'= about 280 to 420 years',960,730,108,GR,k,al=.5);ink(c,'if nothing ever speeds up or slows down',960,810,42,INK,ramp(t,e-1.2),TFM,.5)
def s7b(c,t):
    a,b=A(7,3),A(7,4);paper(c);o=1-ease((t-b+.2)/.5)
    if o>0:
        c.saveLayerAlpha(None,int(255*o));axis(c);k=ease((t-a-.2)/6);x0=X(2000)-10
        c.drawRect(skia.Rect(x0,560,x0+(X(2276)-x0)*cl(k*1.4),640),P(0xFF8A4A22));c.drawRect(skia.Rect(X(2276),560,X(2276)+(X(2416)-X(2276))*cl(k*3.5-2.5),640),skia.Paint(Shader=skia.GradientShader.MakeLinear([(X(2276),0),(X(2416),0)],[0xFF8A4A22,0x308A4A22])))
        ink(c,'iron in the bow',X(2000),530,44,0xFF8A4A22);ink(c,'The last of the iron',960,210,84,al=.5);e=B(7,3);ink(c,'2276',X(2276),460,92,GR,ramp(t,e-3),al=.5);ink(c,'2416',X(2416),460,92,GR,ramp(t,e-1),al=.5);c.restore()
    o=ease((t-b)/.5)
    if o>0:
        c.saveLayerAlpha(None,int(255*o));e=B(7,4);ink(c,'Will the pace stay the same?',960,190,80,al=.5);g=ease((t-e+3.6)/1.6);c.drawRect(skia.Rect(420,300,1500,322),P(INK))
        for i,(x,n,f) in enumerate(((680,'1996',1),(1240,'1998',1+.3*g))):
            for j in range(7):rusticle(c,x-150+j*50,322,(250+90*((j*.618)%1))*f,20*f**.5,(j*.41)%1)
            ink(c,n,x,860,72,al=.5)
        ink(c,'at least 30% more',1240,940,54,RU,g,al=.5);c.restore()
def s7c(c,t):
    a,b=A(7,5),A(7,6);paper(c);c.drawRect(skia.Rect(957,140,963,960),P(INK));k=ease((t-b+.1)/.5)
    for i,(x,h,s,co) in enumerate(((480,'When is the iron gone?','centuries',GR),(1440,'When is the shape gone?','maybe decades',RU))):
        o=ramp(t,(a+1.9) if i==0 else (B(7,5)-4));ink(c,h,x,230,54,INK,o,al=.5);c.save();c.translate(x-395,520);c.scale(.53,.53)
        if o>0:
            c.saveLayerAlpha(None,int(255*o))
            if i==0:mound(c,5)
            else:ship(c,t,D=.9*ease((t-B(7,5)+2)/2.5))
            c.restore()
        c.restore();c.drawRect(skia.Rect(x-440,632,x+440,690),P(0xFFCDBF9C,o));ink(c,s,x,800,72,co,o,al=.5)
    c.drawRoundRect(skia.Rect(1000,150,1880,850),24,24,P(RU,k,10));ink(c,'The shape goes first',960,1010,76,RU,k,al=.5)
def s8(c,t):
    a=[A(8,i) for i in range(6)];D=0
    D+=ease((t-a[1]-1)/6.5)+ease((t-a[3]+.3)/4)+0
    D2=1*ease((t-a[2]-.6)/3.4);xr=ease((t-a[2]+.3)/.9)*(1-ease((t-a[3]-.2)/1))
    D=ease((t-a[1]-1)/6.5)+D2+ease((t-a[3])/3.6)+ease((t-a[4])/3.6)+ease((t-a[4]-4)/3.6)
    wreck(c,t,track(t,[(a[0]-.4,720,20,1.16),(a[1]+1,800,0,1.5),(a[2],800,40,1.35),(a[3]+1,900,70,1.55),(a[4]+2,760,60,1.2),(a[5]+1,740,60,1.16),(a[5]+6,740,80,1.5)]),D=D,xray=xr,fold=ease((t-a[2]-1.6)/3),light=(960,560,1300),la=.9)
    L=['above the hull','the inside','the machines','the plates','the double bottom'];ts=[a[1],a[2],a[3],a[4],a[4]+4.1]
    for i,(s,q) in enumerate(zip(L,ts)):
        o=ramp(t,q)*(1-ease((t-(ts[i+1] if i<4 else a[5])+.1)/.4));tx(c,str(i+1),110,230,170,Y,o);tx(c,s,262,222,74,WHITE,o)
    o=ramp(t,a[0]+.3)*(1-ease((t-a[1]+.2)/.4));tx(c,'The predicted order',960,190,84,WHITE,o,al=.5);o=ramp(t,B(8,5)-1.6);tx(c,'a heap of rust',960,230,110,Y,o,al=.5)
def reef(c,t,n,g=1):
    r=random.Random(21)
    for i in range(n):
        x=90+(i*173.7)%560;(chryso if i%2 else bamboo)(c,x,(sheer(x) if x<470 else 47) -1,r.uniform(13,24)*g,t,i)
def s9a(c,t):a=A(9);wreck(c,t,track(t,[(a-.5,150,0,5.5),(a+4,120,-4,7)]),coral=1,light=(960,520,1150),after=lambda c:reef(c,t,7,.5+.5*ease((t-a)/2.5)))
def s9b(c,t):
    a,b=A(9,1),A(9,2);e=B(9,2);g=ease((t-b-1)/3.5)
    for i in(0,1):
        c.save();c.clipRect(skia.Rect(963*i,0,957+963*i,H));c.translate(-480+960*i,0)
        wreck(c,t,(230,10,4.6),R=.55+.45*i,light=(960,540,800),la=.9,after=lambda c:([ (chryso if j%2 else bamboo)(c,x,sheer(x)-1,(21+7*((j*.6)%1))*(1 if j<2 else g),t,j) for j,x in enumerate((215,262,180,238,290,160)) if (i or j<2) and (j<2 or g>.02)]));c.restore()
    c.drawRect(skia.Rect(956,0,964,H),P(WHITE));tx(c,'1986',480,170,110,WHITE,ramp(t,B(9,1)-3.6),al=.5);tx(c,'2022',1440,170,110,WHITE,ramp(t,B(9,1)-1.6),al=.5);tx(c,'more coral colonies',1440,970,64,Y,ramp(t,e-1.4),al=.5)
def s9c(c,t):
    a=A(9,3);e=B(9,3);u=t-a;sea(c,t,0xFF123F48,0xFF06181E);snow(c,t);c.drawRect(skia.Rect(0,930,W,H),P(0xFF5E3520));[c.drawCircle(50+i*130,975,13,P(0xFF8A4F29)) for i in range(16)];k=ease((u-1)/(e-a-1.5));h=40+700*k
    bamboo(c,1000,932,h,t,3);c.drawLine(1500,930,1500,190,P(WHITE,.9,5))
    for i in range(11):y=930-i*74;c.drawLine(1500,y,1534 if i%5 else 1556,y,P(WHITE,.9,5));tx(c,f'{i*10} cm',1570,y+12,34,SOFT,1 if i%5==0 else 0,TFM)
    tx(c,f'year {int(round(100*(h-40)/700))}',235,480,76,WHITE,ramp(u,.3),al=.5);tx(c,'10 mm a year, at most',235,540,33,Y,ramp(u,1),TFM,.5)
def s9d(c,t):
    a=A(9,4);e=B(9,4);m=a+3.1
    def af(c):
        for i,x in enumerate((705,748,795,842,930)):bamboo(c,x,-62+sag(x),15+4*(i%3),t,i+5)
        for i,x in enumerate((900,990,1075)):squat(c,x+math.sin(t*.35+i)*12,5.5 if 0 else -30+sag(x),.34,t,1 if i%2 else -1)
        brittle(c,870,-28,.45,t)
    wreck(c,t,track(t,[(a-.4,770,-62,7),(a+2.6,800,-60,7),(a+4.8,985,-36,7.6),(e-3.6,1000,-34,7),(e+.3,700,50,1.16)]),light=(960,540,1150),after=af,coral=1)
def s9e(c,t):
    a,b=A(9,5),A(9,6);f=cl((t-a-4.4)/9)
    f=.0 if t<a+4.4 else .34*ease((t-a-4.4)/6);wreck(c,t,track(t,[(a-.4,70,-2,7),(b+3.5,34,14,7.4)]),fall=f,coral=1,light=(960,520,1100),after=lambda c:dust(c,t,20,4,60,130,ease((t-b)/1),.16,.25))
def s10a(c,t):
    a,b=A(10),A(10,1);wreck(c,t,track(t,[(a-.4,200,20,2),(b+1,720,30,1.12),(b+9,730,40,1.06)]),coral=1,light=(960,560,1250))
    tx(c,'What is it turning into?',960,160,80,WHITE,ramp(t,a+.3)*(1-ease((t-b+.3)/.4)),al=.5)
    o=ramp(t,b+.6)*(1-ease((t-A(10,2)+.4)/.4));tx(c,'a ship',360,170,72,SOFT,o*.9,al=.5);tx(c,'a wreck',840,170,72,SOFT,ramp(t,b+2)*(o>0)*o,al=.5);tx(c,'a resting place',1500,170,72,WHITE,ramp(t,b+3.4)*o,al=.5)
def s10b(c,t):
    a=A(10,2);wreck(c,t,track(t,[(a-.4,300,20,2.2),(B(10,2)+1,760,10,1.25)]),coral=1,light=(960,540,1250),after=lambda c:(reef(c,t,14),dust(c,t,300,40,150,1700,ease((t-a-3.5)/2),1.5,-.16)));tx(c,'a reef on a skeleton of iron',960,980,70,WHITE,ramp(t,a+1.2),al=.5)
def twin(c,t,k,y=0):
    c.save();c.clipRect(skia.Rect(-100,-400,-100+1700*k,600));ship(c,t,wire=True)
    r=random.Random(3)
    for i in range(500):x=r.uniform(-60,1500);c.drawCircle(x,floor(x)+r.uniform(0,26),1.6,P(CY,.6))
    c.restore()
    if k<1:x=-100+1700*k;c.drawRect(skia.Rect(x-3,-220,x+3,300),P(WHITE,.9))
def s10c(c,t):
    a,b=A(10,3),A(10,4);c.drawRect(skia.Rect(0,0,W,H),P(0xFF03161C));m=ease((t-b+.1)/1.2)
    for i in range(0,W,80):c.drawLine(i,0,i,H,P(CY,.06,1));
    for i in range(0,H,80):c.drawLine(0,i,W,i,P(CY,.06,1))
    k=ease((t-a-1)/5);z=1.12-.42*m;c.save();c.translate(960,540-250*m);c.scale(z,z);c.translate(-735,-30);twin(c,t,k);c.restore()
    n=int(715000*ease((t-a-1)/5.4));tx(c,f'{n:,} photographs',960,960,84,WHITE,ramp(t,a+1)*(1-m),al=.5)
    if m>0:
        c.saveLayerAlpha(None,int(255*m));c.save();c.clipRect(skia.Rect(0,545,W,H));c.translate(0,270);wreck(c,t,(735,25,.72),coral=1,light=(960,560,1000),la=.85);c.restore();c.restore();c.drawRect(skia.Rect(0,541,W,547),P(WHITE,m))
        tx(c,'will never rust',110,140,56,CY,ramp(t,B(10,4)-1.4))
def s10d(c,t):
    a=A(10,5);u=t-a;wreck(c,t,track(t,[(a-.5,700,40,1.15),(T,60,0,5.5)]),coral=1,light=(960,540,1150-90*cl(u/8)),la=.96,after=lambda c:(reef(c,t,7,.6+.06*u),dust(c,t,90,30,60,500,1,.5)))
    c.drawRect(skia.Rect(0,0,W,H),P(0xFF000000,ease((t-T+1.3)/1.2)))
SH=[(0,s0),(A(1)-.4,s1a),(A(1,1)-.3,s1b),(A(1,2)-.3,s1c),(A(2)-.4,s2a),(A(2,2)-.4,s2b),(A(2,3)-.3,s2c),(A(2,4)-.3,s2d),(A(3)-.4,s3a),(A(3,1)-.3,s3b),(A(3,2)-.3,s3c),(A(3,4)-.3,s3d),(A(4)-.5,s4a),(A(4,1)-.35,s4b),(A(4,2)-.3,s4c),(A(4,3)-.3,s4d),(A(4,4)-.3,s4e),(A(4,5)-.3,s4f),(A(4,6)-.3,s4g),(A(5)-.5,s5a),(A(5,3)-.3,s5b),(A(6)-.5,s6),(A(7)-.5,s7a),(A(7,3)-.3,s7b),(A(7,5)-.3,s7c),(A(8)-.5,s8),(A(9)-.5,s9a),(A(9,1)-.3,s9b),(A(9,3)-.3,s9c),(A(9,4)-.3,s9d),(A(9,5)-.3,s9e),(A(10)-.5,s10a),(A(10,2)-.3,s10b),(A(10,3)-.3,s10c),(A(10,5)-.4,s10d)]
SRC={(1,0):'RMG Greenwich; NOAA',(1,1):'NOAA',(1,2):'Newcastle University, 2019',(2,0):'WHOI',(2,2):'WHOI, Oceanus',(2,3):'WHOI, Oceanus; National Geographic',(3,1):'Glover et al., Proc. R. Soc. B, 2013',(3,2):'Scientific American, 2022',(3,3):'Scientific American; CBS News, 2022',(4,1):'Cullimore & Johnston; NOAA',(4,2):'Cullimore & Johnston; NOAA',(4,3):'Cullimore & Johnston',(4,4):'Cleland et al., Deep-Sea Research I, 2025; NOAA',(4,5):'Sánchez-Porro et al., IJSEM, 2010; National Geographic',(4,6):'Draft genome, Genome Announcements, 2013',(5,1):'Smithsonian Magazine, 2024',(5,2):'Smithsonian Magazine; CBS News, 2024',(5,3):'Newcastle University, 2019',(5,4):'GeekWire',(6,1):'AFP, 2012',(6,2):'AFP, 2012',(6,3):'BBC, via Smithsonian Magazine',(6,4):'Cullimore & Johnston',(7,0):'Cullimore & Johnston',(7,1):'Cullimore & Johnston',(7,2):'Cullimore & Johnston',(7,3):'Our sum from their figures',(7,4):'Cullimore & Johnston',(8,1):'Cullimore & Johnston; Newcastle University, 2019',(8,2):'Cullimore & Johnston',(8,3):'Cullimore & Johnston',(8,4):'Cullimore & Johnston',(8,5):'AFP, 2012',(9,1):'Cleland et al., Deep-Sea Research I, 2025',(9,2):'Cleland et al., Deep-Sea Research I, 2025',(9,3):'Cleland et al., 2025',(9,4):'Cleland et al., 2025; BBC Wildlife',(9,5):'BBC Wildlife, 2026',(10,2):'Cullimore & Johnston',(10,3):'GPS World, 2025'}
PAPER={s2c,s3a,s4f,s5b,s6,s7a,s7b,s7c}
def draw(c,t):
    i=max(j for j,(a,f) in enumerate(SH) if t>=a);a,f=SH[i];k=ease((t-a)/.45)
    if k<1 and i:SH[i-1][1](c,t);c.saveLayerAlpha(None,int(255*k));f(c,t);c.restore()
    else:f(c,t)
    for (s,j),x in SRC.items():
        o=ramp(t,A(s,j)+.4)*(1-ease((t-B(s,j)-.1)/.3))
        if t>A(s,j) and o>0:
            if f in PAPER:ink(c,'Source: '+x,1890,1058,24,INK,o*.75,TFM,1)
            else:tx(c,'Source: '+x,1890,1058,24,SOFT,o*.85,TFM,1)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[]
        for s,q in enumerate(Q):
            for i,(a,b,_) in enumerate(q['L']):ts+=[a+(b-a)*.35,b-.1] if b-a>4 else [b-.1]
        if len(sys.argv)>2:n=int(sys.argv[2]);ts=ts[n*20:n*20+20];sheet(draw,ts,W,H,f'sheet{n}.png',4,480)
        else:print(len(ts))
    elif m=='at':
        ts=[float(x) for x in sys.argv[2:]];sheet(draw,ts,W,H,'at.png',min(len(ts),2),960)
    else:render(draw,T,W,H,'a.wav','video.mp4',crf=22)
