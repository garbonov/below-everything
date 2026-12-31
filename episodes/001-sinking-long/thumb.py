import sys;sys.argv=['x','no'];sys.path.insert(0,'.')
exec(open('v.py').read().split("if __name__")[0])
from PIL import Image
def save(s,p):Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').save(p,quality=93)
s=skia.Surface(1280,720);c=s.getCanvas()
c.drawRect(skia.Rect(0,0,1280,720),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,720)],[0xFF1FA7D4,0xFF0B4C7C,0xFF04121F,0xFF010306],[0,.2,.5,1])))
r=random.Random(2);[c.drawCircle(r.uniform(0,1280),r.uniform(150,720),r.uniform(1,4),P(0xFFD8F2FF,.4)) for _ in range(90)]
q=skia.Path();q.moveTo(0,0);q.lineTo(0,38);[q.lineTo(i*32,38+math.sin(i*.8)*7) for i in range(42)];q.lineTo(1280,0);q.close();c.drawPath(q,P(0xFFE4FAFD))
# giant angler from below, tiny sub
u=20;b=[0,1,2,3];c.save();c.translate(-470,10);c.scale(1.0,1.0);s1000.__globals__['ramp']=lambda *a:0;s1000(c,30,b,-40,1.0);c.restore()
c.save();c.translate(300,330);c.scale(.8,.8);sub0(c,0,0,0,1);c.restore()
f=skia.Font(TFB,150);c.drawString('10,935',44,630,f,P(0xFF010810,.9,0,14));c.drawString('10,935',40,622,f,P(WHITE));c.drawString('m',40+f.measureText('10,935')+14,622,skia.Font(TFB,80),P(Y))
save(s,'thumb.jpg')
s=skia.Surface(800,800);c=s.getCanvas();c.drawRect(skia.Rect(0,0,800,800),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,800)],[0xFF1FA7D4,0xFF073458,0xFF020A13],[0,.45,1])));c.save();c.translate(400,350);c.scale(2.05,2.05);sub0(c,0,0,0,1);c.restore();save(s,'pfp.png')
s=skia.Surface(2560,1440);c=s.getCanvas();c.drawRect(skia.Rect(0,0,2560,1440),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,350),(0,1080)],[0xFF1688B8,0xFF073458,0xFF020A13],[0,.45,1])));r=random.Random(4);[c.drawCircle(r.uniform(0,2560),r.uniform(0,1440),r.uniform(1,5),P(0xFFD8F2FF,.35)) for _ in range(260)]
c.save();c.translate(690,690);sub0(c,0,0,0,1);c.restore();f=skia.Font(TFB,112);c.drawString('BELOW EVERYTHING',850,715,f,P(WHITE));c.drawString('The ocean, and everything under it. Animated.',854,785,skia.Font(TFM,42),P(0xFFCFE6F2));save(s,'banner.jpg')
a=Image.open('thumb.jpg');o=Image.new('RGB',(1280+500,720));o.paste(a);o.paste(Image.open('pfp.png').resize((400,400)),(1330,20));o.paste(Image.open('banner.jpg').resize((480,270)),(1290,440));o.save('art.png')
