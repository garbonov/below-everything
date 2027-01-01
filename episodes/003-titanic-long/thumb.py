import sys;from ship import *
W,H=1280,720
def d(c,t):
    c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[0xFF0B4A5C,0xFF031016])));glow(c,820,230,760,0xFF4FC6D6,.45)
    c.save();c.translate(640,300);c.scale(5.6,5.6);c.rotate(-3);mud(c,False);ship(c,1);mud(c);c.restore()
    c.save();c.translate(640,300);c.scale(5.6,5.6);c.rotate(-3)
    for x,h,s in((12,34,1),(36,26,2),(62,38,3),(92,26,4)):(bamboo if s%2 else chryso)(c,x,sheer(x)-12,h,1,s)
    c.restore()
    c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(700,0)],[0xC0020A0E,0x00020A0E])))
    tx(c,"STILL",45,330,106,WHITE);tx(c,'GROWING',45,440,106,Y)
from PIL import Image
im=Image.fromarray(fr(d,0,W,H)).convert('RGB');im.save('thumb.jpg',quality=92);im.resize((240,135)).save('/tmp/ts.png')
