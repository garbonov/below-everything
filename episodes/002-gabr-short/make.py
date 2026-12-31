import sys;sys.path.insert(0,'../../engine')
from draw import *;import voice
W,H=1080,1920
T,S=voice.build([["This man sank for twelve minutes. Coming back up took him almost fifteen hours."],
["In twenty fourteen, Ahmed Gabr dived to three hundred thirty-two meters. The deepest scuba dive on record."],
["Down there, the water squeezes gas into your blood.","Come up too fast, and it turns into bubbles. Like opening a bottle of soda. Inside your body."],
["So he had to rise slowly. Stop. Wait. And rise again.","He went in that morning. He came out after midnight."],
["The way down is easy.","It's the way back that can kill you."]],'a.wav',scene_gap=.55,dark=(.2,.9))
L=[l for q in S for l in q['L']];s=[q['t'] for q in S]
def depth(t):
    if t<s[1]:return 332.35*ease((t-.2)/2.6)*(1-ease((t-3.0)/2.4))
    if t<s[2]:return 332.35*ease((t-s[1])/4)
    if t<s[3]:return 332.35
    k=(t-s[3])/(S[3]['e']-s[3]+.4);st=min(1,k)*5;return 332.35*(1-min(1,(int(st)+ease((st%1)/.45))/5)*.93)
def clock(t):
    if t<s[1]:return 12*ease((t-.2)/2.6)+888*ease((t-3.0)/2.4)
    if t<s[2]:return 12*ease((t-s[1])/4)
    if t<s[3]:return 12
    return 12+888*min(1,(t-s[3])/(S[3]['e']-s[3]+.4))
def draw(c,t):
    d=depth(t);c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[col(d*1.6,0),col(d*2.2,1)])))
    li=max(0,1-d/330)
    for i in range(6):
        x=60+i*220+math.sin(t*.5+i)*40;c.drawPath(poly([(x,-20),(x+100,-20),(x-210,H),(x-470,H)]),P(WHITE,.13*li))
    r=random.Random(1)
    for i in range(80):
        z=r.uniform(.3,1.1);c.drawCircle(r.uniform(0,W)+math.sin(t+i)*9,(r.uniform(0,2100)-d*7*z)%2100-90,1.6+3*z,P(0xFFD8F2FF,.15+.22*z))
    zoom=ease((t-s[2])/.8)*(1-ease((t-s[3]+.2)/.8));fin=ease((t-s[4])/.8)
    c.save();c.translate(540,1000);c.scale(1+zoom*.75,1+zoom*.75);c.translate(-540,-1000)
    c.drawLine(700,-900,700,2900,P(0xFFF2F6F8,.6,6))
    for m in range(0,340,20):
        yy=1000+(m-d)*13
        if -50<yy<H+50:c.drawRoundRect(skia.Rect(690,yy-5,710,yy+5),4,4,P(Y));f=skia.Font(TFM,30);c.drawString(f'{m} m',726,yy+10,f,P(SOFT,.8))
    yy=1000+(332.35-d)*13
    la=(1-zoom)*(1-ease((yy-1040)/50));c.drawRoundRect(skia.Rect(622,yy+176,778,yy+250),14,14,P(RED,la));tx(c,'332 m',700,yy+227,42,WHITE,la,al=.5)
    glow(c,560,1000,420,0xFF9ED8FF,.2+.1*li);diver(c,560,1000,1.75,0xFF0B1A25,t)
    a=ramp(t,s[2]+.6,2)*(1-ease((t-s[3]-.6)/1));b2=ramp(t,L[3][0]+.5,1.2)*(1-ease((t-s[3]-.8)/1))
    for i in range(46):
        x=470+r.uniform(-75,95);yy=985+r.uniform(-28,40);k=min(1,max(0,a*1.6-i/70));sz=3.5+b2*r.uniform(5,15);w=math.sin(t*5+i)*(2+5*b2)
        if k>0:c.drawCircle(x+w,yy-b2*((t*46+i*31)%130),sz,P(0xFFFFE27A,.9*k) if b2<.5 else P(WHITE,.85*k,3))
    c.restore()
    c.drawRect(skia.Rect(0,0,W,H),P(0xFF010814,.62*ease((clock(t)-480)/250)*(t>s[3])*(1-fin*.55)))
    h=clock(t);v=f'{int(h)} min' if h<60 else f'{int(h//60)} h {int(h%60):02d} min'
    k=ease((t-s[1])/.25);o=1-ease((t-s[1]+.35)/.3) # hook: the contradiction is on screen from frame 0, then the live counter takes over
    if o>0:
        tx(c,'12 min down',500,370,140,WHITE,o,al=.5);tx(c,'almost 15 h up',500,510,116,Y,o,al=.5);tx(c,f'{int(round(d))} m   {v}',500,600,50,SOFT,o,TFM,.5)
    a=k*(1-zoom)*(1-fin);tx(c,f'{int(round(d))} m',500,330,150,WHITE,k*(1-fin),al=.5);tx(c,v,500,424,64,Y,a,al=.5)
    a=ramp(t,s[1]+2.6)*(1-ease((t-s[2]+.2)/.4));tx(c,'Ahmed Gabr',500,560,72,CY,a,al=.5);tx(c,'Red Sea, September 2014',500,614,40,SOFT,a,TFM,.5)
    if fin>0:
        c.drawRoundRect(skia.Rect(150,470,150+17*fin,540),8,8,P(CY));tx(c,'down: 12 min',190,522,48,CY,fin);k=ease((t-s[4]-.7)/1.6);c.drawRoundRect(skia.Rect(150,590,150+720*k+3,660),8,8,P(Y));tx(c,'up: almost 15 h',150,734,48,Y,ramp(t,s[4]+1))
    for q in reversed(L):
        if t>=q[0]:cap(c,q,t);break
    tx(c,'Source: Guinness World Records',500,1500,32,SOFT,ramp(t,s[4]+.8),TFM,.5)
if sys.argv[1]=='still':sheet(draw,[0,1.5,4.6,s[1],s[1]+3.5,s[1]+6,L[2][0]+2.4,L[3][0]+1.5,L[3][0]+4.5,s[3]+1.5,s[3]+4,L[5][0]+1,s[4]+1,T-.6],W,H,'sheet.png',6,330)
else:render(draw,T,W,H,'a.wav','video.mp4',crf=21)
print(T)
