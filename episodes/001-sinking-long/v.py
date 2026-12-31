import json,math,random,subprocess,sys,os,skia
from lib1 import P,ease,out,ramp,TFB,TFM,WHITE
W,H=1920,1080;J=json.load(open('tl.json'));T,SC=J['T'],J['S'];SX,SY=720,470;Y=0xFFF5B52E;CY=0xFF7FF5E4
src=open('../below/v2.py').read();ns=dict(math=math,random=random,skia=skia,P=P,ease=ease,out=out,ramp=ramp,TFB=TFB,TFM=TFM,WHITE=WHITE,W=1080,H=1920)
exec(src[src.index('rgb=lambda') if False else src.index("def glow("):src.index("def cap(")],ns);glow,fsh,diver,sub0=ns['glow'],ns['fsh'],ns['diver'],ns['sub']
rgb=lambda h:((h>>16)&255,(h>>8)&255,h&255)
ST=[(0,0x4FD3E6,0x1688B8),(40,0x1C9CCB,0x0D5E94),(200,0x0C5C93,0x073458),(332,0x083F6B,0x05253F),(1000,0x04121F,0x020A13),(3800,0x030C16,0x01060C),(10935,0x02070E,0x010306)]
def col(d,k):
    for (a,*x),(b,*y) in zip(ST,ST[1:]):
        if d<=b:f=(d-a)/(b-a);p,q=rgb(x[k]),rgb(y[k]);return skia.Color(*[int(u+(v-u)*f) for u,v in zip(p,q)])
    return skia.Color(*rgb(ST[-1][k+1]))
def depth(t):
    p=SC[0]['d']
    for i in range(1,len(SC)):
        a,b=SC[i-1]['e']-.1,SC[i]['t']+.7
        if t<a:return p
        if t<b:return p+(SC[i]['d']-p)*ease((t-a)/(b-a))
        p=SC[i]['d']
    return p
FL=[0]
for n in range(int(T*30)+40):
    t=n/30;m=max([1-abs((t-(SC[i-1]['e']+SC[i]['t'])/2-.2)/1.7) for i in range(1,len(SC))]+[0]);bot=1 if t<SC[13]['t'] else 0;FL.append(FL[-1]+(4.2*bot+max(0,m)*46*(1 if t<SC[13]['t']+1 else 0)))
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
def s0(c,u,b,y,t):
    if y<60:
        q=skia.Path();q.moveTo(0,-20);q.lineTo(0,215+y)
        for i in range(50):q.lineTo(i*40,215+y+math.sin(i*.7+t*1.8)*11)
        q.lineTo(W,-20);q.close();c.drawPath(q,P(0xFFD9F6FB));bx,by=1330,205+y+math.sin(t*1.5)*6
        c.drawPath(poly([(bx-150,by-34),(bx+170,by-42),(bx+120,by+26),(bx-110,by+26)]),P(0xFFE0493E));c.drawRoundRect(skia.Rect(bx-70,by-92,bx+40,by-34),8,8,P(WHITE));c.drawRect(skia.Rect(bx-54,by-80,bx-26,by-58),P(0xFF1C5E80));c.drawRect(skia.Rect(bx-14,by-80,bx+14,by-58),P(0xFF1C5E80));c.drawLine(bx+70,by-40,bx+70,by-130,P(0xFF35505E,1,7))
    a=ramp(u,b[1])*(1-ramp(u,b[2]-.3));x=1350
    if a>0:
        c.drawRoundRect(skia.Rect(x-90,300,x+90,930),20,20,P(0xFF06304B,.75*a));k=ease((u-b[1])/2.6);c.drawLine(x,330,x,330+570*k,P(Y,a,9));c.drawPath(poly([(x-20,318+570*k),(x+20,318+570*k),(x,350+570*k)]),P(Y,a));tag(c,f'{int(10935*k):,} m','straight down',x+120,620,a)
    a=ramp(u,b[2])*(1-ramp(u,b[4]-.3));
    if a>0:
        yy=600+math.sin(t)*10;c.drawRoundRect(skia.Rect(1090,yy-150,1650,yy),70,70,P(0xFFE9EEF0,a));c.drawRect(skia.Rect(1090,yy-88,1650,yy-68),P(0xFFE0493E,a));c.drawRect(skia.Rect(1340,yy-205,1400,yy-145),P(0xFFC9D4D9,a));c.drawCircle(1370,yy+66,68,P(0xFF7C8D97,a));c.drawCircle(1370,yy+66,24,P(0xFFFFE9A8,a));c.drawCircle(1370,yy+66,30,P(0xFF55646D,a,8));tag(c,'Trieste, 1960','4 h 47 min to the bottom',1370,yy+230,ramp(u,b[2]+.6)*a,al=.5)
def s10(c,u,b,y,t):
    for i in range(22):fsh(c,(1050+(i*173)%820+t*46)%2100-60,300+(i*97)%560+y,.7+(i%3)*.25,[0xFFFFC857,0xFFFF8A5B,0xFFF6F1E4][i%3],t)
    a=ramp(u,b[1]);
    if a>0:
        k=ease((u-b[2]-.6)/1.8);r=128*(1-k*.2063);x,yy=1380,400+y;c.drawPath(cub((x,yy-r),(x+r*1.1,yy-r,x+r,yy+r*.5,x,yy+r*1.15),(x-r,yy+r*.5,x-r*1.1,yy-r,x,yy-r)),P(0xFFE0244E,a));c.drawOval(skia.Rect(x-r*.55,yy-r*.65,x-r*.2,yy-r*.1),P(WHITE,.4*a));q=skia.Path();q.moveTo(x,yy+r*1.15);q.cubicTo(x+20,yy+220,x-22,yy+250,x+6,yy+300);c.drawPath(q,P(WHITE,.8*a,4))
        for i in range(8):an=i*math.pi/4+.39;g=r+44+10*math.sin(t*3);p=lambda e:(x+math.cos(an)*e,yy+6+math.sin(an)*e);c.drawLine(*p(g+46),*p(g),P(WHITE,.85*a*k,6));z=p(g);[c.drawLine(*z,z[0]+math.cos(an+s)*17,z[1]+math.sin(an+s)*17,P(WHITE,.85*a*k,6)) for s in(.7,-.7)]
        tag(c,f'{1+k:.1f} atmospheres','half the volume' if k>.9 else 'pressure on your body',x,760+y,a*(1-ramp(u,b[3]-.2)),al=.5)
    a=ramp(u,b[3])
    if a>0:
        for i in range(8):h=20+i*36;kk=ramp(u,b[3]+i*.17);c.drawRoundRect(skia.Rect(1130+i*64,1030-h*kk+y,1176+i*64,1030+y),7,7,P(Y,.9*a))
        tx(c,'+1 atmosphere every 10 m',1382,730+y,44,WHITE,a,al=.5)
def s40(c,u,b,y,t):
    diver(c,1240+u*9,330+y,1.35,0xFF16323F,t);diver(c,1590-u*3,560+y,.95,0xFF16323F,t+1)
    for i in range(9):
        k=(t*.3+i/9)%1;c.drawCircle(1370+u*9+math.sin(k*9+i)*14,300+y-k*330,5+9*k,P(WHITE,.6*(1-k),3))
    a=ramp(u,b[1])
    if a>0:
        for i in range(5):r=60+i*34+math.sin(t*2+i)*9;c.drawCircle(1370+u*9,325+y,r,P(0xFFC9A6FF,.42*a*(1-i*.16),5))
    tag(c,'40 m','most recreational divers stop',1410,830+y,ramp(u,.6),al=.5)
def s200(c,u,b,y,t):
    a=ramp(u,b[1]);yy=300+y+(1-a)*40
    c.drawRect(skia.Rect(0,0,W,max(0,yy)),P(0xFF4FC3E0,.16*a))
    for i in range(48):c.drawLine(i*40+8,yy,i*40+28,yy,P(Y,a,5))
    tx(c,'SUNLIGHT ZONE',1850,yy-28,46,WHITE,a,al=1);tx(c,'TWILIGHT ZONE',1850,yy+66,46,0xFF8FC7EA,ramp(u,b[3]),al=1)
    for x,z,s,k in((1180,560,1.15,0),(1480,700,.8,2),(1690,520,.6,4),(330,760,.5,1)):jelly(c,x,z+y,s,t,k)
def s332(c,u,b,y,t):
    x=1330;c.drawLine(x+70,0,x+70,640+y,P(0xFFF2F6F8,.7,6));dy=-520*(1-ease((u-b[1])/3.6)) if u<b[2]+1.4 else 0;up=ease((u-b[2]-2.1)/7)*250;glow(c,x,470+y+dy-up,250,0xFF9ED8FF,.24);diver(c,x-40,470+y+dy-up,1.3,0xFF0B1A25,t);c.drawRoundRect(skia.Rect(x+4,612+y,x+136,680+y),12,12,P(0xFFE0244E));tx(c,'332 m',x+70,658+y,36,al=.5)
    a=ramp(u,b[1])*(1-ramp(u,b[2]-.3));tag(c,'Ahmed Gabr, 2014','deepest scuba dive on record',x+70,830+y,a,al=.5)
    a=ramp(u,b[2])*(1-ramp(u,b[4]-.2))
    if a>0:
        k1,k2=ease((u-b[2])/1.4),ease((u-b[2]-2.1)/2.6);x0=1010;c.drawRoundRect(skia.Rect(x0,790+y,x0+13*k1+3,828+y),6,6,P(CY,a));tx(c,'12 min down',x0+40,824+y,40,CY,a);c.drawRoundRect(skia.Rect(x0,858+y,x0+800*k2+3,896+y),6,6,P(Y,a));tx(c,'nearly 15 hours up',x0+4,956+y,40,Y,ramp(u,b[2]+2.2)*a)
    a=ramp(u,b[3])*(1-ramp(u,b[4]-.2));r=random.Random(2)
    for i in range(int(26*(a>0))):k=(t*.35+i/26)%1;c.drawCircle(x-90+r.uniform(-120,120),520+y-up-k*170,4+k*9,P(WHITE,.7*a*(1-k),3))
def s1000(c,u,b,y,t):
    r=random.Random(3);a=ramp(u,b[2],1.4)
    for i in range(34):x,yy=r.uniform(60,1880),r.uniform(80,1040);k=max(0,math.sin(t*1.3+i*2.1));glow(c,x,yy+y,26+r.uniform(0,34),[CY,0xFF6FA8FF,0xFFB58CFF][i%3],.75*a*k)
    k=ease((u-b[2]-1)/1.5);lx,ly=1180+math.sin(t*.9)*18,430+y+math.sin(t*1.5)*14;glow(c,lx,ly,250,CY,.55*k);c.drawCircle(lx,ly,17,P(0xFFDFFFF9,k))
    k=ease((u-b[3]-.2)/1.1);
    if k>0:
        x,yy=1460-40*k,560+y;c.save();c.translate(x,yy);c.scale(1.65,1.65);j=10+16*ease((u-b[3]-1.2)/.5)
        b_=skia.Path();b_.moveTo(-160,-14);b_.cubicTo(-130,-130,70,-190,210,-40);b_.lineTo(330,-110);b_.lineTo(300,20);b_.lineTo(330,140);b_.lineTo(210,70);b_.cubicTo(80,220,-90,210,-160,90+j);b_.lineTo(-20,44);b_.close();c.drawPath(b_,P(0xFF20384A,k));c.drawPath(b_,P(CY,.35*k,3))
        for i in range(6):
            z=-148+i*22;c.drawPath(poly([(z-7,-8+i*9),(z+1,30+i*8),(z+9,-6+i*9)]),P(0xFFE9FFFB,k));c.drawPath(poly([(z-7,84+j-i*7),(z+1,46+j-i*5),(z+9,82+j-i*7)]),P(0xFFE9FFFB,k))
        c.drawCircle(-52,-56,18,P(0xFFE9FFFB,k));c.drawCircle(-57,-55,8,P(0xFF02070F,k));c.restore();q=skia.Path();q.moveTo(x-90,yy-190);q.cubicTo(x-130,yy-330,lx+60,ly-140,lx,ly);c.drawPath(q,P(0xFF4B6B7E,k,8));c.drawCircle(lx,ly,17,P(0xFFDFFFF9))
    tag(c,'1,000 m','the last trace of sunlight',1400,880+y,ramp(u,.6)*(1-ramp(u,b[3])),al=.5)
def s2086(c,u,b,y,t):
    k=out((u-b[1]+.2)/2.4);y0=1200-k*730+y;X=1400;m=[(-900,1500),(-560,980),(-400,780),(-300,820),(-190,420),(-130,450),(0,0),(60,130),(120,110),(260,500),(330,470),(480,860),(760,1500)];p=poly([(X+a,y0+d) for a,d in m]);c.drawPath(p,P(0xFF15293A));c.save();c.clipPath(p,True)
    c.drawPath(poly([(X+a,y0+d) for a,d in((-300,-10),(0,-20),(300,560),(190,420),(140,480),(60,330),(0,440),(-60,310),(-120,480),(-170,390),(-210,470))]),P(0xFFBFD6E4));c.drawPath(poly([(X,y0),(X+50,y0+600),(X-30,y0+1500),(X+800,y0+1500),(X+800,y0)]),P(0xFF02070F,.38));c.restore()
    a=ramp(u,b[1]+3.2);
    if a>0:c.drawLine(X,y0-24,X,40,P(Y,a,6));[c.drawLine(X,z,X+s*18,z+g*26,P(Y,a,6)) for z,g in((y0-24,-1),(40,1)) for s in(-1,1)];tag(c,'2,086 m','to the surface',X+36,230+y,a)
    tag(c,'Mount Everest','8,849 m tall',1075,760+y,ramp(u,b[1]+1),WHITE,.5)
def s2500(c,u,b,y,t):
    g=ease((u-b[1]+.3)/1.6);yy=1080-g*230+y;c.drawPath(cub((0,yy+20),(400,yy-60,800,yy+50,1100,yy-10),(1400,yy-70,1700,yy+30,1920,yy),(3200,2600,-1300,2600,0,yy+20)),P(0xFF241C1C))
    for x,h,w in((1230,300,54),(1420,430,72),(1630,250,50)):
        hh=h*g;glow(c,x,yy-hh,240,0xFFFF6A2B,.45*g);c.drawPath(cub((x-w*1.5,yy+40),(x-w,yy-hh*.4,x-w*.8,yy-hh*.8,x-w*.5,yy-hh),(x-w*.2,yy-hh-14,x+w*.2,yy-hh-14,x+w*.5,yy-hh),(x+w*.7,yy-hh*.7,x+w*1.2,yy-hh*.3,x+w*1.6,yy+40)),P(0xFF4A3630));c.drawOval(skia.Rect(x-w*.5,yy-hh-10,x+w*.5,yy-hh+12),P(0xFFFFB057,g))
        for i in range(15):k=(t*.2+i/15)%1;c.drawCircle(x+math.sin(k*7+i+x)*26*k+k*60,yy-hh-k*430,15+k*62,P(0xFF3A3F47,.5*g*(1-k),0,9))
    a=ramp(u,b[3]+1.6)
    if a>0:
        for i in range(24):
            x=1060+i*31+(i%3)*7;h=(95+(i*37)%80)*a;q=skia.Path();q.moveTo(x,yy+40);q.quadTo(x+math.sin(t+i)*16,yy-h*.5,x+math.sin(t*1.2+i)*20,yy-h);c.drawPath(q,P(0xFFE9E2D3,1,11));c.drawCircle(x+math.sin(t*1.2+i)*20,yy-h-6,13,P(0xFFE0344E))
        for i in range(4):
            x=960+i*230+math.sin(t*.7+i)*36;z=yy+52+(i%2)*46;c.drawOval(skia.Rect(x-36,z-20,x+36,z+20),P(0xFFF3E9DA));[c.drawLine(x+s*28,z+6,x+s*(58+5*j),z+14+j*9+math.sin(t*6+j)*3,P(0xFFF3E9DA,1,6)) for s in(-1,1) for j in range(3)]
    tag(c,'400 °C','and it never boils',1250,200+y,ramp(u,b[2]+3)*(1-ramp(u,b[3]-.2)),al=.5);tag(c,'1977','the first vents are found',1250,200+y,ramp(u,b[3])*(1-ramp(u,b[4]-.2)),al=.5);tag(c,'Life without sunlight','powered by chemistry',1250,200+y,ramp(u,b[4]),CY,.5)
def s2992(c,u,b,y,t):
    k=ease((u-.6)/6);x=2500-k*1080-u*6;yy=420+y+math.sin(t*.8)*20;w=math.sin(t*2)*26;c.save();c.translate(x,yy);c.rotate(-3);co=0xFF5B7385
    c.drawPath(cub((-470,26),(-420,-20,-380,-110,-250,-128),(-60,-160,220,-110,430,-14+w*.3),(480,-60+w,560,-100+w,620,-92+w),(580,-40+w,570,10+w,600,66+w),(540,60+w,480,36+w,430,20+w*.3),(240,110,-60,150,-260,116),(-370,96,-420,60,-470,26)),P(co));c.drawPath(cub((-440,34),(-300,60,-60,90,300,60),(60,140,-200,140,-320,104),(-380,86,-420,60,-440,34)),P(0xFF93A9B7,.8));c.drawPath(cub((120,-116),(150,-170,200,-176,236,-168),(214,-140,212,-110,226,-88),(190,-100,150,-110,120,-116)),P(co));c.drawPath(cub((-150,96),(-140,170,-90,206,-50,214),(-70,170,-70,130,-76,104),(-100,100,-130,98,-150,96)),P(0xFF4A6070));c.drawCircle(-330,-22,10,P(0xFF0A131A));c.drawCircle(-333,-25,3,P(WHITE));q=skia.Path();q.moveTo(-466,30);q.quadTo(-410,40,-370,14);c.drawPath(q,P(0xFF33454F,1,5));[c.drawLine(-120+i*70,-70+(i%2)*40,-60+i*70,-50+(i%3)*30,P(0xFFA9BCC8,.6,4)) for i in range(5)];c.restore()
    tag(c,"Cuvier's beaked whale",'2,992 m, the deepest mammal dive',1380,790+y,ramp(u,b[2])*(1-ramp(u,b[3]-.2)),al=.5);a=ramp(u,b[3]);tag(c,'2 h 17 min','on one breath',1380,790+y,a,CY,.5)
def s3800(c,u,b,y,t):
    yy=770+y+520*ease((u-b[2]-.3)/2.2);X=880
    if yy<1250:
        c.drawPath(cub((0,yy+160),(500,yy+100,1100,yy+190,1920,yy+120),(3200,2600,-1300,2600,0,yy+160)),P(0xFF18242C));h=cub((X,yy-150),(X+20,yy-60,X+50,yy+60,X+95,yy+165),(X+500,yy+175,X+800,yy+170,1960,yy+165),(1960,yy+60,1960,yy-20,1960,yy-60),(1500,yy-86,1200,yy-110,X,yy-150));c.drawPath(h,P(0xFF2D3F4C));c.save();c.clipPath(h,True);c.drawRect(skia.Rect(0,yy+72,W,yy+190),P(0xFF5B3527));r=random.Random(6)
        for i in range(46):x=r.uniform(X+20,1920);z=yy-130+(x-X)*.07;c.drawLine(x,z,x+r.uniform(-5,5),z+r.uniform(40,190),P(0xFF8A4B2F,.55,r.uniform(4,12)))
        c.restore();[c.drawCircle(X+90+i*52,yy-58+(i*52)*.07,10,P(0xFF0B141B)) for i in range(19)]
        for i in range(17):x=X+16+i*62;z=yy-148+(x-X)*.08;c.drawLine(x,z,x,z-40,P(0xFF52697A,1,5))
        c.drawLine(X+16,yy-188,1920,yy-110,P(0xFF52697A,1,5));c.drawRect(skia.Rect(1330,yy-210,1930,yy-110),P(0xFF26363F));c.drawRect(skia.Rect(1430,yy-280,1930,yy-208),P(0xFF2C3E48));[c.drawRect(skia.Rect(1460+i*70,yy-262,1500+i*70,yy-230),P(0xFF0B141B)) for i in range(7)];c.drawLine(1230,yy-120,1110,yy-560,P(0xFF52697A,1,16));glow(c,SX+260,yy-30,520,0xFFFFE9B0,.17);tag(c,'The Titanic','about 3,800 m down',1560,300+y+(yy-770-y),ramp(u,b[1]),WHITE,.5)
    a=ramp(u,b[2]+1.2)
    if a>0:
        x0,x1,y0,y1=1080,1800,230,980;c.drawRoundRect(skia.Rect(x0-30,y0-60,x1+30,y1+40),26,26,P(0xFF071B2A,.85*a));g=lambda d:y0+d/10935*(y1-y0-20);q=poly([(x0,g(3800)),(x0+250,g(4000)),(x0+330,g(6200)),(x0+390,g(10935)),(x0+450,g(6000)),(x0+520,g(3600)),(x1,g(3700)),(x1,y1),(x0,y1)]);c.drawPath(q,P(0xFF32414B,a));c.drawLine(x0,y0,x1,y0,P(0xFF4FC3E0,a,6));k=g(3800);c.drawCircle(x0+385,k,15,P(Y,a));tx(c,'you',x0+412,k+14,42,Y,a);tx(c,'35%',x0+20,y0+90,70,WHITE,ramp(u,b[3]));tx(c,'of the way',x0+20,y0+134,32,0xFFD3E6F0,ramp(u,b[3]),TFM)
def s6000(c,u,b,y,t):
    k=ease((u+.2)/2.5);g=(1-k)*500
    c.drawPath(poly([(0,0+y),(330-g,60+y),(400-g,300+y),(350-g,560+y),(460-g,820+y),(430-g,1100),(0,1100)]),P(0xFF16222B));c.drawPath(poly([(1920,40+y),(1500+g,120+y),(1440+g,380+y),(1520+g,620+y),(1390+g,900+y),(1420+g,1100),(1920,1100)]),P(0xFF1C2B35));r=random.Random(8)
    for i in range(20):x=r.choice([r.uniform(0,300)-g,r.uniform(1560,1900)+g]);z=r.uniform(120,1040)+y;c.drawLine(x,z,x+r.uniform(30,90),z+r.uniform(-14,22),P(0xFF2C404D,1,6))
    a=ramp(u,b[1])*(1-ramp(u,b[2]-.2))
    if a>0:
        X,Yy=1090,560;c.drawRoundRect(skia.Rect(X-40,Yy-160,X+700,Yy+290),26,26,P(0xFF071B2A,.93*a));m=ease((u-b[1]-1)/5)*70;c.save();c.clipRect(skia.Rect(X-40,Yy-160,X+700,Yy+290));q=skia.Path();q.moveTo(X-60+m,Yy-10);q.lineTo(X+230+m*.6,Yy);q.quadTo(X+330+m*.4,Yy+20,X+470+m*.5,Yy+230+m*.4);c.drawPath(q,P(0xFF4C7893,a,60));c.drawPath(poly([(X+350,Yy+4),(X+400,Yy-36),(X+720,Yy-70),(X+720,Yy+60),(X+470,Yy+90)]),P(0xFF8A6A4F,a));c.restore();c.drawLine(X+20,Yy-86,X+170,Yy-86,P(Y,a,8));c.drawPath(poly([(X+170,Yy-104),(X+204,Yy-86),(X+170,Yy-68)]),P(Y,a));tx(c,'trench',X+290,Yy-50,38,WHITE,a,al=.5)
    a=ramp(u,b[2]);tx(c,'HADAL ZONE',960+200,520+y,110,WHITE,a,al=.5) if False else None;tag(c,'THE HADAL ZONE','6,000 m and deeper',1010,300+y,a,WHITE,0)
def s8336(c,u,b,y,t):
    k=ease((u-b[1]+1.6)/2.2);x=2050-k*690+math.sin(t*.5)*40;yy=500+y+math.sin(t*.9)*24;s=1.35;glow(c,x,yy,380,0xFFFFD9DF,.2*k);c.save();c.translate(x,yy);c.scale(s,s);w=lambda i:math.sin(t*4-i*.8)*(4+i*5)
    top=[(-190,-6),(-170,-62),(-90,-78),(0,-56+w(1)),(90,-36+w(2)),(180,-20+w(3)),(270,-6+w(4))];bo=[(270,4+w(4)),(180,20+w(3)),(90,38+w(2)),(0,60+w(1)),(-90,66),(-160,46),(-190,-6)];q=skia.Path();q.moveTo(*top[0]);p=top+bo
    for i in range(1,len(p)-1):q.quadTo(*p[i],(p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2)
    q.close();c.drawPath(q,P(0xFFF6D5DA,.95));c.drawPath(q,P(0xFFFFF1F3,.8,3));c.drawOval(skia.Rect(-120,0,-20,56),P(0xFFE8A9B3,.6));c.drawCircle(-142,-24,9,P(0xFF20222B));m=skia.Path();m.moveTo(-186,10);m.quadTo(-168,24,-146,18);c.drawPath(m,P(0xFFB77C86,1,4));f=skia.Path();f.moveTo(-90,24);f.cubicTo(-60,60,-40,100+w(1),-20,104+w(1));f.cubicTo(-30,60,-40,30,-60,16);f.close();c.drawPath(f,P(0xFFEFBBC4,.9));c.restore()
    tag(c,'Snailfish, 8,336 m','the deepest fish ever filmed',1380,820+y,ramp(u,b[2]),al=.5)
def s9000(c,u,b,y,t):
    X,Yy=1370,500+y;hit=b[1]+2.0;sh=max(0,1-(u-hit)/1.3)*(u>hit);X+=math.sin(t*70)*16*sh;Yy+=math.cos(t*61)*13*sh;c.drawCircle(X,Yy,330,P(0xFF46545D));c.drawCircle(X,Yy,330,P(0xFF2F3A41,1,16));[c.drawCircle(X+math.cos(i*math.pi/8)*292,Yy+math.sin(i*math.pi/8)*292,13,P(0xFF2F3A41)) for i in range(16)];c.save();q=skia.Path();q.addCircle(X,Yy,244);c.clipPath(q,True);c.drawRect(skia.Rect(X-250,Yy-250,X+250,Yy+250),P(0xFF5A4322));glow(c,X,Yy-120,330,0xFFFFDC8A,.7)
    lk=ease((u-b[4])/.6)*(1-ease((u-b[4]-2.2)/.6))
    for s in(-1,1):
        x=X+s*88;c.drawRoundRect(skia.Rect(x-66,Yy+70,x+66,Yy+280),40,40,P(0xFF2B3A46 if s<0 else 0xFF4A3B34));c.drawCircle(x,Yy+10,50,P(0xFFE2B58E));c.drawPath(cub((x-52,Yy+4),(x-50,Yy-66,x+50,Yy-66,x+52,Yy+4),(x+20,Yy-22,x-20,Yy-22,x-52,Yy+4)),P(0xFF3B2A20 if s<0 else 0xFF6B5A4A));o=-s*lk*14;[c.drawCircle(x+e*17+o,Yy+14,6,P(0xFF20222B)) for e in(-1,1)]
    c.restore();c.drawCircle(X,Yy,244,P(0xFF1C2429,1,20))
    if u>hit:
        r=random.Random(4);g=out((u-hit)/.5)
        for i in range(9):
            an=i*.7+r.uniform(-.2,.2);x,yy=X+120,Yy-120;q=skia.Path();q.moveTo(x,yy)
            for z in range(4):an+=r.uniform(-.45,.45);l=r.uniform(24,62)*g;x+=math.cos(an)*l;yy+=math.sin(an)*l;q.lineTo(x,yy)
            c.drawPath(q,P(WHITE,.85,4))
        fl=max(0,1-(u-hit)/.25);c.drawRect(skia.Rect(0,0,W,H),P(WHITE,.5*fl))
    tag(c,'January 23, 1960','Jacques Piccard and Don Walsh',X,950+y,ramp(u,.8),WHITE,.5)
def floor(c,yy):
    c.drawPath(cub((0,yy),(500,yy-40,1100,yy+44,1920,yy-10),(3200,2600,-1300,2600,0,yy)),P(0xFF3B352B));glow(c,SX,yy+40,560,0xFFFFE9B0,.26);r=random.Random(5);[c.drawCircle(r.uniform(0,W),yy+r.uniform(40,300),r.uniform(3,10),P(0xFF5B5243,.8)) for _ in range(110)]
def amph(c,x,yy,t,a,s=1):
    glow(c,x,yy,95*s,0xFFFFC9B0,.35*a);c.save();c.translate(x,yy);c.scale(s,s);c.drawArc(skia.Rect(-44,-26,44,40),185,170,False,P(0xFFFFE3D3,a,23));[c.drawLine(-28+z*11,-4,-34+z*11+math.sin(t*15+z)*5,25,P(0xFFFFE3D3,a,4)) for z in range(6)];c.drawLine(38,-4,74,-25,P(0xFFFFE3D3,a,4));c.drawCircle(33,-6,4,P(0xFF5A1D1D,a));c.restore()
def s10935(c,u,b,y,t):
    yy=800+y*.8;floor(c,yy);a=ramp(u,.5)*(1-ramp(u,b[1]-.2));tag(c,'10,935 m','the deepest known point on Earth',1400,380,a,WHITE,.5)
    a=ramp(u,b[1]+5)*(1-ramp(u,b[2]-.2))
    if a>0:
        for i in range(50):
            k=ramp(u,b[1]+5+i*.045,.3);x=1080+(i%10)*72;z=250+(i//10)*76;c.save();c.translate(x,z-(1-k)*30);c.scale(.62,.62);c.drawPath(cub((-52,0),(-46,-14,30,-16,52,-2),(40,12,-40,14,-52,0)),P(WHITE,k*a));c.drawPath(poly([(-10,0),(16,0),(-14,40),(-26,40)]),P(0xFFB9CBD6,k*a));c.drawPath(poly([(-50,-2),(-38,-4),(-52,-30),(-62,-30)]),P(0xFFB9CBD6,k*a));c.restore()
        tx(c,'50 jumbo jets',1404,690,60,Y,ramp(u,b[1]+7)*a,al=.5)
    a=ramp(u,b[2]+2.5,1.5)*(1-ramp(u,b[3]+.2,1.5))
    if a>0:
        for i in range(26):c.drawCircle(300+i*62+math.sin(t*.5+i)*40,yy-60-(i*53)%220,110+(i*31)%80,P(0xFF7A6C54,.2*a,0,28))
        tag(c,'20 minutes','then they had to leave',1400,300,ramp(u,b[2])*(1-ramp(u,b[3]-.2)),al=.5)
    a=ramp(u,b[3]+1)
    for i in range(8 if a>0 else 0):amph(c,980+i*118+math.sin(t*1.1+i*2)*30,yy-70-(i%3)*70+math.sin(t*2.4+i)*10,t,ramp(u,b[3]+1+i*.22),.95)
    a=ramp(u,b[5]-.6,1.6)
    if a>0:
        x,z=1350+math.sin(t*.6)*26,yy-330+math.sin(t*.8)*14;f=math.sin(t*1.2)*12;glow(c,x,z,300,WHITE,.18*a);c.drawPath(cub((x-90,z-100),(x-110+f,z,x-120,z+90,x-84+f,z+130),(x-20,z+146,x+50,z+140,x+96-f,z+122),(x+118,z+60,x+92+f,z-20,x+84,z-100),(x+60,z-84,x+50,z-70,x+36,z-66),(x+10,z-58,x-20,z-60,x-42,z-68),(x-60,z-76,x-76,z-92,x-90,z-100)),P(0xFFF4F7F9,.86*a));[c.drawArc(skia.Rect(x+s*62-26,z-170,x+s*62+26,z-60),180,180,False,P(0xFFF4F7F9,.86*a,11)) for s in(-1,1)];[c.drawLine(x-50+i*34,z-40,x-60+i*38+f,z+110,P(0xFFC4D0D8,.7*a,3)) for i in range(4)]
def s99(c,u,b,y,t):
    yy=800;floor(c,yy);a=ramp(u,b[1])*(1-ramp(u,b[3]+1.2,1))
    if a>0:
        k=ease((u-b[1])/4)
        for i in range(28):
            for j in range(13):c.drawRect(skia.Rect(990+i*30,170+j*30,1016+i*30,196+j*30),P(0xFF183246,a*ramp(u,b[1]+(i+j)*.06)))
        z=ramp(u,b[2]);x0,y0=1410,356;c.drawRect(skia.Rect(x0+10,y0+10,x0+13,y0+13),P(Y,z*a));c.drawCircle(x0+11,y0+11,26+6*math.sin(t*4),P(Y,z*a,4));tx(c,'less than 0.001%',1406,640,66,Y,z*a,al=.5);tx(c,'of the deep sea floor has been seen',1406,686,32,0xFFD3E6F0,z*a,TFM,.5)
    a=ramp(u,b[4]-.4,1.6)
    if a>0:
        c.drawRect(skia.Rect(0,0,W,H),P(0xFF0B2233,a));p=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,560)],[skia.ColorSetA(0xFFFFB37A,int(255*a)),skia.ColorSetA(0xFFFFE3B8,int(255*a))]));c.drawRect(skia.Rect(0,0,W,560),p);c.drawCircle(1300,530,92,P(0xFFFFF4D6,a));c.drawRect(skia.Rect(0,560,W,900),P(0xFF1F7FA3,a));[c.drawLine(1300-120+((i*67)%240)-0,580+i*22,1300-60+((i*67)%240),580+i*22,P(0xFFFFE9C0,.7*a,5)) for i in range(12)]
        q=skia.Path();q.moveTo(0,900)
        for i in range(49):q.lineTo(i*40,880+math.sin(i*.35+t*1.2)*12)
        q.lineTo(W,H);q.lineTo(0,H);q.close();c.drawPath(q,P(0xFFE2C08D,a));person(c,560,960,3.1,skia.ColorSetA(0xFF24323C,int(255*a)))
        a2=ramp(u,b[5]+2.4,1);ff=skia.Font(TFB,104);c.drawString('BELOW EVERYTHING',W/2-ff.measureText('BELOW EVERYTHING')/2,300,ff,P(0xFF0B2233,a2))
DR=[s0,s10,s40,s200,s332,s1000,s2086,s2500,s2992,s3800,s6000,s8336,s9000,s10935,s99]
def hud(c,t,d,a):
    c.drawRoundRect(skia.Rect(60,60,470,262),24,24,P(0xFF021019,.42*a));s=f'{int(round(d)):,}';f=skia.Font(TFB,92);w=f.measureText(s);c.drawString(s,88,160,f,P(WHITE,a));c.drawString('m',98+w,160,skia.Font(TFB,44),P(Y,a));c.drawString(f'{int(round(d*3.28084)):,} ft',90,202,skia.Font(TFM,32),P(0xFFCFE6F2,a));m=d/10935*287;hh=int(m//60);c.drawString(f'falling for {hh} h {int(m%60):02d} min' if hh else f'falling for {int(round(m))} min',90,243,skia.Font(TFM,28),P(Y,a))
    x=1880;c.drawLine(x,120,x,960,P(WHITE,.22*a,5));k=120+840*d/10935;c.drawLine(x,120,x,k,P(Y,.9*a,5));c.drawCircle(x,k,11,P(Y,a))
def draw(c,t):
    d=depth(t);c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[col(d,0),col(d,1)])));li=max(0,1-d/420);lamp=ease((d-180)/500)
    for i in range(9 if li>0 else 0):x=140+i*250+math.sin(t*.4+i)*50;c.drawPath(poly([(x,-20),(x+110,-20),(x-120,H),(x-380,H)]),P(WHITE,.12*li))
    r=random.Random(1);f=FL[min(len(FL)-1,int(t*30))]
    for i in range(130):z=r.uniform(.25,1.15);x=(r.uniform(0,W)+math.sin(t*.6+i)*12)%W;yy=(r.uniform(0,1250)-f*z)%1250-80;c.drawCircle(x,yy,1.4+3*z,P(0xFFD8F2FF,.12+.24*z))
    end=t>SC[14]['L'][4][0]+.9
    for i,q in enumerate(SC):
        nx=SC[i+1]['t'] if i<14 else 1e9;t0=q['t']-1.1 if i else -9;t1=q['e']+.15 if i<14 else 1e9
        if t<t0 or t>t1+1.25:continue
        ent=(1-out((t-t0)/1.5))*1150 if i not in(0,14) else 0;ex=-ease((t-t1)/1.25)*1350 if i<13 else 0
        if i==13 and t>=SC[14]['t']-1.1:continue
        DR[i](c,t-q['t'],[l[0]-q['t'] for l in q['L']],ent+ex,t)
    if not end:
        sy=SY+math.sin(t*1.3)*13;s0x=SX+math.sin(t*.37)*22;sw=ease((t-SC[8]['t']-2)/2)*(1-ease((t-SC[9]['t']+1)/2));c.save();c.translate(s0x,sy);c.scale(.95,.95);sub0(c,0,0,t,lamp);c.restore()
        hud(c,t,d,ramp(t,.4,1))
    c.drawRect(skia.Rect(0,0,W,H),P(0xFF000000,max(0,1-t/.6)+ease((t-T+1)/.9)))
def fr(t):
    s=skia.Surface(W,H);draw(s.getCanvas(),t);return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
if __name__=='__main__':
    from PIL import Image
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[3:]] or [SC[i]['L'][j][1]-.3 for i in range(15) for j in range(len(SC[i]['L']))];n=len(ts);C=6;sh=Image.new('RGB',(C*380,((n+C-1)//C)*214))
        for k,t in enumerate(ts):sh.paste(Image.fromarray(fr(t)).convert('RGB').resize((380,214),3),(k%C*380,k//C*214))
        sh.save(sys.argv[2])
    else:
        i,N=int(sys.argv[2]),int(sys.argv[3]);n=round(T*30);a,b=n*i//N,n*(i+1)//N
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',f'tmp{i}.mp4'],stdin=subprocess.PIPE)
        for k in range(a,b):ff.stdin.write(fr(k/30).tobytes())
        ff.stdin.close();assert ff.wait()==0;os.replace(f'tmp{i}.mp4',f's{i}.mp4')
