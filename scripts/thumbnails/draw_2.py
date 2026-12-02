from iso import *
import math, sys

TARGET_W, MAX_H = 0.58 * 1536, 0.80 * 1024


class Fit(Scene):
    def __init__(s, *a, **kw):
        super().__init__(*a, **kw); s.pts = []; s.n = 0; s.track = True
    def p(s, x, y, z):
        q = super().p(x, y, z)
        if s.track: s.pts.append(q)
        return q
    def nx(s):
        s.n += 1; return s.n
    def shadow(s, x, y, rx, ry):
        s.track = False; super().shadow(x, y, rx, ry); s.track = True
    def cyl(s, x, y, z, r, h, col, top=None, order=None, extra=''):
        super().cyl(x, y, z, r, h, col, top=top, order=order, extra=extra)
        rx, ry = r*C*math.sqrt(2)*s.k, r*S*math.sqrt(2)*s.k
        (bx, by), (tx, ty) = s.p(x, y, z), s.p(x, y, z+h)
        s.pts += [(bx-rx, by+ry), (bx+rx, ty-ry)]
    def face_x(s, x, y0, y1, z0, z1, col, order):
        s.items.append((order, s.poly([(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)], PAL.get(col,col))))
    def face_y(s, y, x0, x1, z0, z1, col, order):
        s.items.append((order, s.poly([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)], PAL.get(col,col))))
    def disc_x(s, x, yc, zc, r, col, order):
        s.items.append((order, s.poly([(x, yc+r*math.cos(t*math.pi/16), zc+r*math.sin(t*math.pi/16)) for t in range(32)], PAL.get(col,col))))
    def disc_z(s, xc, yc, z, r, col, order):
        s.items.append((order, s.poly([(xc+r*math.cos(t*math.pi/16), yc+r*math.sin(t*math.pi/16), z) for t in range(32)], PAL.get(col,col))))


def render(name, build):
    probe = Fit(cx=0, cy=0, k=1.0); build(probe)
    xs = [a for a, _ in probe.pts]; ys = [b for _, b in probe.pts]
    w, h = max(xs)-min(xs), max(ys)-min(ys)
    k = min(TARGET_W/w, MAX_H/h)
    s = Fit(cx=768-k*(max(xs)+min(xs))/2, cy=540-k*(max(ys)+min(ys))/2, k=k); build(s)
    xs = [a for a, _ in s.pts]; ys = [b for _, b in s.pts]
    print(f'{name}: k={k:.2f} w={(max(xs)-min(xs))/1536:.0%} x={min(xs):.0f}..{max(xs):.0f} y={min(ys):.0f}..{max(ys):.0f}')
    open(f'thumbs-svg/{name}.svg', 'w').write(s.svg())


def janus(s):
    s.shadow(300, 300, 520, 190)
    L, T, H = 560, 26, 80
    s.box(0, 0, 0, L, L, 22, 'sand', order=0)
    s.box(0, 0, 22, L, T, H, 'cream', order=1)
    s.box(0, T, 22, T, L-T, H, 'cream', order=2)
    s.box(190, 190, 22, 180, 180, 250, 'steel', order=3)
    s.box(215, 215, 272, 130, 130, 18, 'brand', order=4)
    for i in range(5):
        s.box(370, 205, 70+i*36, 3, 150, 12, 'charcoal', order=5+i*.01)
    s.box(L-T, T, 22, T, L-T, H*.7, 'cream', order=8)
    s.box(T, L-T, 22, L-2*T, T, H*.7, 'cream', order=9)


def md_html(s):
    ax, ay, bx, by = -260, 0, 20, -180
    s.shadow(ax+130, ay+170, 230, 90); s.shadow(bx+150, by+180, 260, 100)
    for i in range(5):
        s.box(ax+i*4, ay-i*3, i*14, 260, 340, 14, 'paper' if i % 2 == 0 else 'cream', order=i)
    for j, ln in enumerate([200, 170, 210, 120, 190, 150]):
        s.box(ax+30, ay+40+j*48, 70, ln, 14, 2, 'charcoal', order=10+j*.01)
    s.box(bx, by, 0, 300, 360, 50, 'paper', order=20)
    s.box(bx+30, by+30, 50, 240, 300, 14, 'steel', order=21)
    s.box(bx+50, by+50, 64, 200, 120, 40, 'sage', order=22)
    s.box(bx+50, by+200, 64, 90, 120, 40, 'sand', order=23)
    s.box(bx+160, by+200, 64, 90, 120, 40, 'cream', order=24)
    s.box(bx+100, by+340, 50, 110, 60, 36, 'brand', order=25)


def batteries(s):
    specs = [(-190, 190, 50, 160, 'steel'), (0, 0, 64, 220, 'sage'), (210, -210, 82, 300, 'charcoal')]
    for i, (x, y, r, h, c) in enumerate(specs):
        s.shadow(x, y, r*1.9, r*.8)
        s.cyl(x, y, 0, r, h, c, order=i*3)
        s.cyl(x, y, h, r*.42, 22, 'brand' if i == 2 else 'cream', order=i*3+1)


def monitoring(s):
    s.shadow(0, 0, 330, 130); s.shadow(360, -80, 90, 40)
    s.box(-300, -220, 0, 520, 480, 24, 'sand', order=0)
    s.box(-120, -90, 24, 200, 180, 330, 'charcoal', order=2)
    for i in range(6):
        s.box(80, -70, 60+i*46, 4, 140, 24, 'steel', order=3+i*.01)
        s.box(82, 40, 68+i*46, 3, 14, 8, 'sage', order=3.5+i*.01)
    s.cyl(360, -80, 0, 34, 16, "cream", order=10)
    s.cyl(360, -80, 16, 10, 330, "cream", order=10.1)
    s.cyl(360, -80, 346, 36, 44, "brand", order=10.2)


def orchestration(s):
    s.shadow(0, 0, 470, 180)
    R, c = 380, 70
    cubes = [(R*math.cos(t*math.pi/6+math.pi/12), R*math.sin(t*math.pi/6+math.pi/12)) for t in range(12)]
    for i, (x, y) in enumerate(cubes):
        s.box(x-c/2, y-c/2, 0, c, c, c, 'steel' if i % 2 else 'sage', order=x+y)
    s.box(-170, -170, 0, 340, 340, 50, 'sand', order=-1)
    s.box(-120, -120, 50, 240, 240, 50, 'cream', order=-0.9)
    s.box(-70, -70, 100, 140, 140, 50, 'paper', order=-0.8)
    s.box(-40, -40, 150, 80, 80, 150, 'charcoal', order=-0.7)
    s.box(-40, -40, 300, 80, 80, 20, 'brand', order=-0.6)


def safe(s):
    s.shadow(190, 190, 380, 150)
    W, D, H = 380, 380, 300
    for (fx, fy) in [(20, 20), (W-50, 20), (20, D-50), (W-50, D-50)]:
        s.box(fx, fy, 0, 30, 30, 22, 'charcoal', order=fx+fy-1000)
    s.box(0, 0, 22, W, D, H, 'steel', order=0)
    s.box(W, 30, 52, 10, D-60, H-60, 'sand', order=1)
    s.disc_x(W+10.5, 190, 180, 62, 'cream', order=2)
    s.disc_x(W+10.6, 190, 180, 40, 'brand', order=3)
    s.box(W+10, 70, 110, 14, 18, 110, 'charcoal', order=4)


def cabinet_monitor(s):
    s.shadow(-80, 200, 260, 110); s.shadow(240, -220, 230, 90)
    W, D = 240, 280
    s.box(-200, 60, 0, W, D, 380, 'cream', order=0)
    for i in range(3):
        z = 20 + i*120
        s.box(-180, 60+D, z, W-40, 10, 100, 'sand', order=1+i*.1)
        s.box(-100, 60+D+10, z+60, 40, 10, 14, 'charcoal', order=1.05+i*.1)
    s.box(200, -300, 0, 160, 200, 18, 'charcoal', order=-5)
    s.box(250, -215, 18, 30, 30, 90, 'charcoal', order=-4.9)
    s.box(240, -420, 108, 30, 440, 270, 'charcoal', order=-4.8)
    s.face_x(270.5, -400, 0, 128, 358, 'steel', order=-4.7)
    for j, hgt in enumerate([60, 110, 80, 150, 120]):
        s.face_x(271, -370+j*62, -330+j*62, 150, 150+hgt, 'sage', order=-4.6)
    s.disc_x(271, -40, 320, 16, 'brand', order=-4.5)


def beacon(s):
    s.shadow(0, 0, 260, 100); s.shadow(320, -320, 230, 90)
    s.box(-120, -120, 0, 240, 240, 60, 'charcoal', order=0)
    s.cyl(0, 0, 60, 90, 20, 'steel', order=1)
    s.cyl(0, 0, 80, 74, 170, 'brand', order=2)
    s.cyl(0, 0, 250, 86, 24, 'cream', order=3)
    gx, gy = 300, -480
    s.box(gx-20, gy, 0, 80, 320, 20, 'sand', order=10)
    s.box(gx, gy, 20, 40, 40, 300, 'cream', order=10.1)
    for i in range(6):
        s.box(gx+14, gy+60+i*38, 20, 12, 12, 270, 'steel', order=10.2+i*.01)
    s.box(gx, gy+280, 20, 40, 40, 300, 'cream', order=10.3)
    s.box(gx-10, gy-10, 320, 60, 340, 30, 'cream', order=10.4)


def gear(s, x, y, r, h, col, order, teeth):
    tw = 2*math.pi*r/teeth*.5
    ring = []
    for i in range(teeth):
        a = 2*math.pi*i/teeth
        tx, ty = x+(r+tw*.45)*math.cos(a), y+(r+tw*.45)*math.sin(a)
        ring.append((tx+ty, tx, ty))
    for key, tx, ty in sorted(ring):
        o = order - .4 if key < x+y else order + .4
        s.box(tx-tw/2, ty-tw/2, 0, tw, tw, h, col, order=o+key*1e-5)
    s.cyl(x, y, 0, r, h, col, order=order)
    s.cyl(x, y, h, r*.22, 10, 'charcoal', order=order+.01)


def gears(s):
    s.shadow(0, 0, 520, 200)
    big = 150
    gear(s, 0, 0, big, 70, 'brand', 0, 16)
    for i, (ang, r, col) in enumerate([(-135, 90, 'steel'), (-15, 105, 'sage'), (105, 80, 'sand')]):
        d = big + r + 28
        gear(s, d*math.cos(math.radians(ang)), d*math.sin(math.radians(ang)), r, 70, col, (d*math.cos(math.radians(ang))+d*math.sin(math.radians(ang)))/400, max(8, int(16*r/big)))


def sliding(s):
    c, g, n = 90, 34, 8
    s.shadow((n*(c+g))/2, 45, 560, 140)
    s.box(-30, -40, 0, n*(c+g)+30-g+30, c+80, 16, 'sand', order=-10)
    a, b = 3, 5
    x0, x1 = a*(c+g)-20, b*(c+g)+c+20
    y0, y1 = -22, c+22
    s.box(x0, y0, 16, x1-x0, 16, 58, 'brand', order=a-.5)
    s.box(x0, y0, 16, 16, y1-y0, 58, 'brand', order=a-.4)
    for i in range(n):
        s.box(i*(c+g), 0, 16, c, c, c, 'paper' if a <= i <= b else 'steel', order=i)
    s.box(x1-16, y0, 16, 16, y1-y0, 58, 'brand', order=b+.4)
    s.box(x0, y1-16, 16, x1-x0, 16, 58, 'brand', order=b+.5)


def stairs(s):
    n, step = 7, 100
    s.shadow(-n*step/2+80, 150, 480, 150)
    for i in range(n-1, -1, -1):
        s.box(-i*step, 0, 0, step, 540, (i+1)*60, 'cream' if i % 2 else 'sand', order=-i)
    tx = -(n-1)*step
    s.box(tx+40, 250, n*60, 12, 12, 240, 'charcoal', order=10)
    s.box(tx+52, 256, n*60+150, 140, 4, 90, 'brand', order=11)


def msa(s):
    s.shadow(260, 260, 500, 190)
    s.box(-40, -40, 0, 600, 600, 18, 'sand', order=-1)
    z = 18
    s.box(0, 0, z, 200, 200, 300, 'steel', order=0)
    s.box(60, 60, z+300, 80, 80, 26, 'brand', order=0.1)
    s.box(200, 70, z+70, 120, 60, 40, 'paper', order=1)
    s.box(70, 200, z+70, 60, 120, 40, 'paper', order=1.1)
    s.box(320, 0, z, 200, 200, 210, 'sage', order=2)
    s.box(0, 320, z, 200, 200, 150, 'cream', order=2.1)
    s.box(390, 200, z+60, 60, 120, 40, 'paper', order=3)
    s.box(200, 390, z+60, 120, 60, 40, 'paper', order=3.1)
    s.box(320, 320, z, 200, 200, 130, 'charcoal', order=4)


def harness(s):
    s.shadow(250, 100, 520, 170)
    s.box(-40, -60, 0, 640, 280, 40, 'sand', order=0)
    for i in range(3):
        s.box(i*200+10, 0, 40, 140, 160, 1, 'charcoal', order=1+i*.01)
    s.box(30, 20, 41, 100, 120, 200, 'steel', order=2)
    s.cyl(280, 80, 41, 60, 160, 'sage', order=3)
    s.shadow(480, 80, 110, 40)
    s.box(430, 20, 300, 100, 120, 150, 'brand', order=4)


SCENES = {
    'local-llm-agent-ide-janus': janus,
    'markdown-for-agents-html-for-humans': md_html,
    'model-selection-strategy': batteries,
    'monitoring-outside-the-failure-domain': monitoring,
    'orchestration-structure': orchestration,
    'persistence-is-not-recovery': safe,
    'pico-memory-is-not-live-state': cabinet_monitor,
    'sentinel-ai-alert-boundary': beacon,
    'session-policy-sync': gears,
    'sliding-window-agent-context': sliding,
    'sprint-journey': stairs,
    'system-architecture-overview': msa,
    'toward-model-agnostic-harness': harness,
}

if __name__ == '__main__':
    for name in (sys.argv[1:] or SCENES):
        render(name, SCENES[name])
