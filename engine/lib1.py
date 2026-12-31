import skia, math, random, subprocess, sys, os
W, H, FPS = 1080, 1920, 30
F = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
NAVY, RED, ORANGE, TEAL, GREEN, WHITE = 0xFF0B2B3C, 0xFFE0244E, 0xFFFF7A1A, 0xFF0F8C8C, 0xFF2E9E5B, 0xFFFFFFFF
DUR = [5.5, 7.0, 6.5, 9.0, 7.0, 6.5]

def tf(w=900):
    base = skia.Typeface('Montserrat', skia.FontStyle(w, 5, skia.FontStyle.kUpright_Slant))
    return base
TFB, TFM = tf(900), tf(600)
def P(col, a=1.0, stroke=0, blur=0):
    p = skia.Paint(AntiAlias=True, Color=col); p.setAlphaf(((col >> 24) & 255) / 255 * max(0, min(1, a)))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def out(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def ramp(t, a, d=.45): return out((t - a) / d)
def text(c, s, x, y, size, col=NAVY, a=1, face=None, maxw=900):
    f = skia.Font(face or TFB, size); f.setSubpixel(True)
    w = f.measureText(s)
    if w > maxw: size *= maxw / w; f.setSize(size); w = f.measureText(s)
    c.drawString(s, x - w / 2, y, f, P(col, a)); return w
def head(c, t, start, lines, y=330, size=92, end=99):
    a = ramp(t, start) * (1 - ease((t - end) / .3))
    if a <= 0: return
    for i, (s, col) in enumerate(lines):
        k = ramp(t, start + i * .14) * (1 - ease((t - end) / .3))
        text(c, s, W / 2, y + i * size * 1.16 + (1 - k) * 34, size, col, k)
def nh(c, x, y, r, a=1, col=RED, label=None):
    c.drawCircle(x, y, r * 1.5, P(col, .18 * a)); c.drawCircle(x, y, r, P(col, a))
    c.drawCircle(x - r * .32, y - r * .36, r * .2, P(WHITE, .55 * a))
    if label:
        f = skia.Font(TFB, r * .72); w = f.measureText(label); c.drawString(label, x - w / 2, y + r * .26, f, P(WHITE, a))

def fish(c, x, y, s, t, flip=False, dull=0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    wag = math.sin(t * 6) * 16
    main = skia.Color(255, int(122 + 50 * dull), int(26 + 90 * dull)); dark = skia.Color(224, int(84 + 50 * dull), int(20 + 80 * dull))
    tail = skia.Path(); tail.moveTo(-120, 0); tail.cubicTo(-190, -30, -230, -120 + wag, -300, -128 + wag)
    tail.cubicTo(-268, -60 + wag, -268, -30 + wag, -246, wag * .8); tail.cubicTo(-268, 40 + wag, -268, 80 + wag, -296, 132 + wag)
    tail.cubicTo(-230, 120 + wag, -190, 36, -120, 0); tail.close(); c.drawPath(tail, P(dark, .92))
    for k in (-.7, -.3, .3, .7):
        q = skia.Path(); q.moveTo(-150, k * 14); q.quadTo(-210, k * 70 + wag * .5, -262, k * 130 + wag); c.drawPath(q, P(WHITE, .28, 3))
    d = skia.Path(); d.moveTo(-70, -78); d.cubicTo(-60, -150, 20, -168, 60, -92); d.lineTo(-70, -60); d.close(); c.drawPath(d, P(dark))
    b = skia.Path(); b.moveTo(172, 6); b.cubicTo(140, -70, 60, -106, -10, -98); b.cubicTo(-80, -90, -122, -36, -142, 0)
    b.cubicTo(-122, 36, -80, 92, -8, 100); b.cubicTo(70, 106, 142, 74, 172, 6); b.close(); c.drawPath(b, P(main))
    c.save(); c.clipPath(b, True)
    c.drawOval(skia.Rect(-130, 30, 180, 170), P(0xFFFFE3B8, .85))
    for i in range(6):
        for j in range(4):
            c.drawArc(skia.Rect.MakeXYWH(-112 + i * 27 + (j % 2) * 13, -70 + j * 28, 30, 30), -70, 140, False, P(dark, .45, 3))
    c.restore()
    c.drawArc(skia.Rect(40, -62, 104, 66), 100, 160, False, P(dark, 1, 7))
    fin = skia.Path(); fw = math.sin(t * 5 + 1) * 12; fin.moveTo(20, 34); fin.cubicTo(0, 60, -40, 92 + fw, -66, 84 + fw); fin.cubicTo(-50, 56 + fw, -30, 34, 20, 34); fin.close()
    c.drawPath(fin, P(dark))
    c.drawCircle(118, -22, 21, P(WHITE)); c.drawCircle(123, -21, 12, P(NAVY)); c.drawCircle(127, -26, 4, P(WHITE))
    m = skia.Path(); m.moveTo(166, 14); m.quadTo(152, 24, 142, 20); c.drawPath(m, P(0xFFA83C0A, 1, 5))
    c.restore()

def bg(c, a, b):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [a, b])); c.drawRect(skia.Rect(0, 0, W, H), p)
def rays(c, t):
    for i in range(5):
        x = 80 + i * 240 + math.sin(t * .4 + i) * 40; q = skia.Path(); q.moveTo(x, 0); q.lineTo(x + 90, 0); q.lineTo(x - 160, H); q.lineTo(x - 380, H); q.close()
        c.drawPath(q, P(WHITE, .13))
def bubbles(c, t, x, y0, n=7, top=720):
    for i in range(n):
        k = (t * .22 + i / n) % 1; y = y0 - k * (y0 - top); c.drawCircle(x + math.sin(k * 14 + i) * 16, y, 6 + 9 * k, P(WHITE, .75 * (1 - k), 3))
def plant(c, x, y, h, t, col, n=5):
    for i in range(n):
        o = (i - n / 2) * 24; sw = math.sin(t * 1.1 + i * .8 + x) * 26; hh = h * (1 - .13 * abs(i - n / 2))
        q = skia.Path(); q.moveTo(x + o * .4 - 11, y); q.cubicTo(x + o - 24, y - hh * .5, x + o + sw, y - hh * .7, x + o * 1.7 + sw, y - hh)
        q.cubicTo(x + o + sw + 22, y - hh * .6, x + o + 20, y - hh * .4, x + o * .4 + 11, y); q.close(); c.drawPath(q, P(col, .95))
def ground(c, y=1560):
    q = skia.Path(); q.moveTo(0, y); q.cubicTo(300, y - 50, 700, y + 46, W, y - 14); q.lineTo(W, H); q.lineTo(0, H); q.close(); c.drawPath(q, P(0xFFE8C98F))
    r = random.Random(3)
    for _ in range(150): c.drawCircle(r.uniform(0, W), r.uniform(y + 40, H), r.uniform(4, 11), P(r.choice([0xFFC99F5E, 0xFFF6E2B8, 0xFFB98C50]), .8))

def s1(c, t):
    bg(c, 0xFFE9FBFB, 0xFF8AD8DC); rays(c, t); ground(c)
    plant(c, 150, 1590, 560, t, 0xFF3BA36B); plant(c, 930, 1600, 430, t + 2, 0xFF2C8A60, 6)
    bubbles(c, t, 860, 1540)
    x = -200 + out(t / 2.3) * 760 + math.sin(t) * 16; fish(c, x, 1090 + math.sin(t * 1.6) * 24, 1.45, t)
    r = random.Random(8); k = ease((t - 2.7) / .8)
    for i in range(26):
        nh(c, r.uniform(80, 1000) + math.sin(t + i) * 12, r.uniform(740, 1500) + math.cos(t * .8 + i) * 12, r.uniform(9, 19), k * .9)
    head(c, t, .15, [('Air ini bening.', NAVY)], 370, 112, 2.4)
    head(c, t, 2.7, [('Tapi bisa', NAVY), ('meracuni ikanmu.', RED)], 330, 104)

def s2(c, t):
    bg(c, 0xFFD8F4F5, 0xFF5FBFC8); rays(c, t)
    z = 1.6 + 1.7 * ease(t / 1.8); fx, fy = 540 - 72 * z * ease(t / 1.8), 1130; fish(c, fx, fy, z, t * .6)
    gx, gy = fx + 42 * z, fy + 4
    r = random.Random(5)
    for i in range(30):
        st = 1.7 + i * .15
        if t < st: continue
        k = min(1, (t - st) / 3.2); an = math.radians(r.uniform(95, 265)); dist = out(k) * r.uniform(170, 520)
        nh(c, gx + math.cos(an) * dist, gy + math.sin(an) * dist * .72 + math.sin(t * 2 + i) * 8, r.uniform(16, 27), min(1, k * 8))
    head(c, t, .2, [('Racunnya keluar dari', NAVY), ('insang ikan sendiri.', RED)], 330, 88, 3.6)
    head(c, t, 3.9, [('Namanya', NAVY), ('amonia.', RED)], 330, 112)

def glass(c, x, y, w, h, t, ph):
    q = skia.Path(); q.moveTo(x - w / 2, y); q.lineTo(x - w * .4, y + h); q.lineTo(x + w * .4, y + h); q.lineTo(x + w / 2, y);
    c.save(); cl = skia.Path(q); cl.close(); c.clipPath(cl, True); wy = y + h * .16
    v = skia.Path(); v.moveTo(x - w, wy)
    for i in range(21): v.lineTo(x - w + i * w / 10, wy + math.sin(i * .9 + t * 2 + ph) * 5)
    v.lineTo(x + w, y + h); v.lineTo(x - w, y + h); v.close(); c.drawPath(v, P(0xFF9BE0E6, .8)); c.restore()
    c.drawPath(q, P(NAVY, 1, 9)); c.drawLine(x - w * .36, y + h * .25, x - w * .31, y + h * .75, P(WHITE, .8, 12))
def s3(c, t):
    bg(c, 0xFFFFF6E3, 0xFFFFE2B0); c.drawRect(skia.Rect(0, 1500, W, H), P(0xFFD9A860)); c.drawRect(skia.Rect(0, 1500, W, 1516), P(0xFFBF8B45))
    for i, x in enumerate((300, 780)):
        k = ramp(t, .1 + i * .18, .6); glass(c, x, 940 + (1 - k) * 500, 350, 560, t, i * 2)
        text(c, 'AB'[i], x, 1620 + (1 - k) * 500, 84, WHITE)
    k = ease((t - 4.1) / .6); r = random.Random(2)
    for i in range(17): nh(c, 780 + r.uniform(-112, 112) + math.sin(t * 1.4 + i) * 7, r.uniform(1080, 1450) + math.cos(t + i) * 7, r.uniform(12, 20), k)
    head(c, t, .2, [('Gelas mana yang', NAVY), ('beramonia?', RED)], 330, 100, 3.7)
    head(c, t, 4.0, [('B. Tapi mata', NAVY), ('tidak bisa tahu.', RED)], 330, 100)
    if t > 4.6: text(c, 'Tidak berwarna, tidak berbau.', W / 2, 610, 50, NAVY, ramp(t, 4.6), TFM)

def s4(c, t):
    bg(c, 0xFF0D3547, 0xFF071F2B)
    k = ease((t - 3.4) / 1.8); ph = 7 + k; frac = 100 / (1 + 10 ** (.09018 + 2729.92 / 301.15 - ph)); order = list(range(100)); random.Random(11).shuffle(order)
    for n in range(100):
        i, j = n % 10, n // 10; x, y = 162 + i * 74, 730 + j * 74; a = ramp(t, .3 + n * .006, .3)
        lit = max(0, min(1, frac - order.index(n) + .32))
        c.drawCircle(x, y, 22 * a, P(0xFF3E7286));
        if lit > 0: nh(c, x, y, 25 + 2 * math.sin(t * 5 + n), lit * a)
    x0, x1, yy = 190, 800, 1550; c.drawLine(x0, yy, x1, yy, P(0xFF3E7286, 1, 16)); xx = x0 + (x1 - x0) * k
    c.drawLine(x0, yy, xx, yy, P(ORANGE, 1, 16)); c.drawCircle(xx, yy, 34, P(ORANGE))
    text(c, f'pH {ph:.1f}'.replace('.', ','), max(270, min(720, xx)), 1650, 64, WHITE)
    head(c, t, .2, [('Pada pH 7, hanya 0,7%', WHITE), ('berbentuk beracun.', 0xFFFF6E8C)], 330, 78, 3.0)
    head(c, t, 5.0, [('pH 8: jadi 6,5%.', WHITE), ('Lebih dari 9 kali lipat.', 0xFFFF6E8C)], 330, 82)
    text(c, 'NH₃ terhadap amonia total, suhu 28 °C', W / 2, 560, 36, 0xFFB9D6E0, ramp(t, .8), TFM)

def bact(c, x, y, t, col, s=1):
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 2 + x) * 9); c.scale(s, s)
    for i in range(5):
        q = skia.Path(); q.moveTo(-50 + i * 25, 30); q.quadTo(-56 + i * 25 + math.sin(t * 6 + i) * 10, 48, -50 + i * 25, 62); c.drawPath(q, P(col, 1, 6))
    c.drawRoundRect(skia.Rect(-82, -40, 82, 40), 40, 40, P(col)); c.drawCircle(26, -8, 9, P(WHITE)); c.drawCircle(58, -8, 9, P(WHITE)); c.drawCircle(28, -7, 4, P(NAVY)); c.drawCircle(60, -7, 4, P(NAVY))
    q = skia.Path(); q.moveTo(32, 12); q.quadTo(43, 24, 54, 12); c.drawPath(q, P(WHITE, 1, 5)); c.restore()
def s5(c, t):
    bg(c, 0xFFEAF7EC, 0xFFA9DDBB)
    cols = [(RED, 'Amonia', 'beracun'), (ORANGE, 'Nitrit', 'masih beracun'), (GREEN, 'Nitrat', 'jauh lebih aman')]
    ys = (790, 1130, 1470)
    c.drawLine(300, ys[0], 300, ys[2], P(WHITE, .9, 120))
    for i in range(9):
        k = ((t * .2 + i / 9) % 1); y = ys[0] + k * (ys[2] - ys[0]); col = cols[0][0] if k < .25 else cols[1][0] if k < .75 else cols[2][0]
        nh(c, 300 + math.sin(k * 20 + i) * 22, y, 17, ramp(t, .5), col)
    for i, (col, a, b) in enumerate(cols):
        k = ramp(t, .4 + i * .6); c.drawCircle(300, ys[i], 92 * k, P(WHITE)); nh(c, 300, ys[i], 66 * k, k, col, ['NH₃', 'NO₂', 'NO₃'][i])
        f = skia.Font(TFB, 66); c.drawString(a, 440, ys[i] + 6, f, P(col if i != 1 else 0xFFC95300, k)); f = skia.Font(TFM, 42); c.drawString(b, 440, ys[i] + 62, f, P(NAVY, k))
    for i in range(2):
        k = ramp(t, 1.2 + i * .6); bact(c, 300, (ys[i] + ys[i + 1]) / 2, t, [TEAL, 0xFF3C6FC4][i], k)
    head(c, t, .1, [('Penolongnya:', NAVY), ('bakteri di filter.', TEAL)], 330, 94, 3.6)
    head(c, t, 3.9, [('Filter baru perlu', NAVY), ('6–8 minggu.', RED)], 330, 100)

def s6(c, t):
    bg(c, 0xFFE9FBFB, 0xFF8AD8DC); rays(c, t); ground(c, 1610); fish(c, 250 + t * 14, 1420 + math.sin(t * 1.6) * 16, .72, t)
    k = ease((t - 1.5) / 1.6); x, top, bot = 540, 850, 1330
    body = skia.Path(); body.addRoundRect(skia.Rect(x - 82, top - 60, x + 82, bot), 82, 82); mix = lambda a, b: int(a + (b - a) * k)
    c.save(); c.clipRect(skia.Rect(0, top, W, H)); c.drawPath(body, P(WHITE, .6)); c.save(); c.clipPath(body, True)
    c.drawRect(skia.Rect(x - 90, top + 130, x + 90, bot), P(skia.Color(mix(245, 40), mix(226, 150), mix(120, 90)))); c.restore(); c.drawPath(body, P(NAVY, 1, 9)); c.restore()
    c.drawLine(x - 104, top, x + 104, top, P(NAVY, 1, 14)); c.drawLine(x - 48, top + 170, x - 48, bot - 90, P(WHITE, .6, 12))
    for i in range(3):
        q = (t - .5 - i * .45) / .5
        if 0 < q < 1:
            y = 740 + q * q * 240; d = skia.Path(); d.moveTo(x, y - 40); d.cubicTo(x + 8, y - 14, x + 26, y, x + 26, y + 16); d.arcTo(skia.Rect(x - 26, y - 10, x + 26, y + 42), 0, 180, False); d.cubicTo(x - 26, y, x - 8, y - 14, x, y - 40); d.close(); c.drawPath(d, P(TEAL))
    head(c, t, .1, [('Satu-satunya cara', NAVY), ('tahu: uji airnya.', RED)], 330, 98)
    a = ramp(t, 3.0); c.drawRoundRect(skia.Rect(290, 1690 - 1130 + 0, 790, 1690 - 1130 + 96), 48, 48, P(NAVY, a)); text(c, '@TetesUji', W / 2, 626, 54, WHITE, a)
    text(c, 'Sumber: Univ. of Florida IFAS, FA031 (2022)', W / 2, 722, 36, NAVY, ramp(t, 3.2), TFM, 860)

S = [s1, s2, s3, s4, s5, s6]
def frame(i, t):
    surf = skia.Surface(W, H); S[i](surf.getCanvas(), t); return surf
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        import numpy as np
        from PIL import Image
        pts = [(0, 1.5), (0, 4.5), (1, 3), (1, 6), (2, 2.5), (2, 5.8), (3, 2.2), (3, 7.5), (4, 3), (4, 6), (5, 2), (5, 5.5)]
        sh = Image.new('RGB', (6 * 360, 2 * 640))
        for n, (i, t) in enumerate(pts):
            im = Image.fromarray(frame(i, t).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((360, 640), 3); sh.paste(im, (n % 6 * 360, n // 6 * 640))
        sh.save('still.png')
    else:
        i = int(sys.argv[2]); tmp = f'tmp{i}.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        for n in range(round(DUR[i] * FPS)): ff.stdin.write(frame(i, n / FPS).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, f's{i}.mp4')
