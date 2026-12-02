from iso import *
import math

TARGET_W, MAX_H, CENTER = 0.58 * 1536, 0.66 * 1024, (768, 535)


class Fit(Scene):
    def __init__(s):
        super().__init__(0, 0, 1.0)
        s.pts = []

    def p(s, x, y, z):
        q = super().p(x, y, z)
        s.pts.append(q)
        return q

    def cyl(s, x, y, z, r, h, col, **kw):
        rx, ry = r * C * math.sqrt(2), r * S * math.sqrt(2)
        for zz in (z, z + h):
            a, b = Scene.p(s, x, y, zz)
            s.pts += [(a - rx, b - ry), (a + rx, b + ry)]
        super().cyl(x, y, z, r, h, col, **kw)

    def shadow(s, *a):
        pass


def ball(s, x, y, z, r, col, order=None):
    t, l, d = tone(PAL.get(col, col))
    a, b = s.p(x, y, z + r)
    if isinstance(s, Fit):
        s.pts += [(a - r, b - r), (a + r, b + r)]
    gid = f'b{len(s.items)}{int(x)}{int(y)}{int(z)}'
    g = (f'<defs><radialGradient id="{gid}" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="{t}"/>'
         f'<stop offset=".55" stop-color="{l}"/><stop offset="1" stop-color="{d}"/></radialGradient></defs>'
         f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r*s.k:.1f}" fill="url(#{gid})"/>')
    s.items.append((order if order is not None else x + y + z, g))


def face(s, pts, col, order):
    s.items.append((order, s.poly(pts, PAL.get(col, col))))


def glass(s, *a, opacity=.38, **kw):
    s.box(*a, **kw)
    o, g = s.items.pop()
    s.items.append((o, f'<g opacity="{opacity}">{g}</g>'))


def render(draw, name):
    f = Fit()
    draw(f)
    xs = [q[0] for q in f.pts]
    ys = [q[1] for q in f.pts]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    k = min(TARGET_W / w, MAX_H / h)
    cx = CENTER[0] - (min(xs) + max(xs)) / 2 * k
    cy = CENTER[1] - (min(ys) + max(ys)) / 2 * k
    s = Scene(cx, cy, k)
    draw(s)
    open(f'thumbs-svg/{name}.svg', 'w').write(s.svg())


def agents(s):
    s.shadow(200, 200, 330, 120)
    s.box(-20, -20, 0, 440, 440, 22, 'sand', order=-100)
    cols = ['steel', 'sage', 'cream']
    n = 0
    for i in range(4):
        for j in range(4):
            if 0 < i < 3 and 0 < j < 3:
                continue
            x, y = 15 + i * 100, 15 + j * 100
            s.box(x, y, 22, 70, 70, 70, cols[n % 3])
            n += 1
    s.cyl(200, 200, 22, 62, 130, 'brand', order=400)


def training(s):
    s.shadow(150, 150, 300, 110)
    s.box(0, 0, 0, 280, 150, 110, 'steel', order=0)
    s.box(-4, -4, 110, 288, 158, 14, 'steel', order=1)
    s.box(105, 65, 124, 12, 20, 44, 'charcoal', order=2)
    s.box(163, 65, 124, 12, 20, 44, 'charcoal', order=3)
    s.box(105, 65, 168, 70, 20, 12, 'charcoal', order=4)
    s.box(-60, 200, 0, 240, 170, 20, 'cream', order=5)
    s.box(-60, 200, 20, 240, 170, 7, 'sage', order=6)
    s.box(-20, 300, 27, 170, 24, 24, 'brand', order=7)
    s.box(150, 300, 27, 34, 24, 24, 'sand', order=8)


def contract(s):
    s.shadow(250, 100, 420, 130)
    s.box(0, 0, 0, 440, 180, 180, 'steel', order=0)
    for i in range(9):
        x = 30 + i * 44
        s.box(x, 180, 12, 12, 6, 156, 'steel', order=1 + i * .01)
    s.box(500, 90, 0, 190, 12, 250, 'paper', order=2)
    for i, (w, col) in enumerate([(130, 'sand'), (150, 'sand'), (110, 'sand'), (140, 'sand'), (90, 'sage')]):
        z = 190 - i * 34
        face(s, [(525, 102.5, z), (525 + w, 102.5, z), (525 + w, 102.5, z + 10), (525, 102.5, z + 10)], col, 3)
    s.box(565, 84, 232, 60, 24, 34, 'brand', order=4)


def ci(s):
    s.shadow(250, 100, 380, 120)
    s.box(0, 0, 0, 320, 260, 10, 'steel', order=0)
    line = mix(PAL['steel'], '#ffffff', .55)
    for u in range(40, 320, 40):
        face(s, [(u, 0, 10), (u + 3, 0, 10), (u + 3, 260, 10), (u, 260, 10)], line, 1)
    for v in range(40, 260, 40):
        face(s, [(0, v, 10), (320, v, 10), (320, v + 3, 10), (0, v + 3, 10)], line, 1)
    for a, b in [((60, 90), (260, 90)), ((60, 90), (60, 170)), ((60, 170), (260, 170)), ((260, 90), (260, 170)),
                 ((127, 90), (127, 170)), ((194, 90), (194, 170))]:
        (x1, y1), (x2, y2) = a, b
        face(s, [(x1 - 3, y1 - 3, 10), (x2 + 3, y1 - 3, 10), (x2 + 3, y2 + 3, 10), (x1 - 3, y2 + 3, 10)] if y1 == y2
             else [(x1 - 3, y1, 10), (x1 + 3, y1, 10), (x2 + 3, y2, 10), (x2 - 3, y2, 10)], 'paper', 2)
    s.box(380, 40, 0, 85, 85, 85, 'cream', order=10)
    s.box(465, 40, 0, 85, 85, 170, 'sand', order=11)
    s.box(550, 40, 0, 85, 85, 170, 'sage', order=12)
    s.box(550, 40, 170, 85, 85, 85, 'brand', order=13)


def deleting(s):
    s.shadow(60, 60, 260, 100)
    s.box(-260, 60, 0, 70, 70, 70, 'sand', order=-10)
    s.box(-190, 160, 0, 70, 70, 70, 'cream', order=-9)
    inner = tone(PAL['charcoal'])[0]
    s.cyl(60, 60, 0, 110, 210, 'steel', top=inner, order=0)
    a, b = s.p(60, 60, 210)
    rx, ry = 110 * C * math.sqrt(2) * s.k, 110 * S * math.sqrt(2) * s.k
    rim = (f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" '
           f'stroke="{tone(PAL["steel"])[0]}" stroke-width="{14*s.k:.1f}"/>')
    s.items.append((1, rim))
    s.box(30, 30, 300, 70, 70, 70, 'brand', order=2)


def devexp(s):
    s.shadow(180, 120, 330, 110)
    s.box(0, 0, 0, 320, 220, 14, 'steel', order=0)
    key = tone(PAL['steel'])[2]
    face(s, [(25, 30, 14), (295, 30, 14), (295, 140, 14), (25, 140, 14)], key, 1)
    face(s, [(110, 160, 14), (210, 160, 14), (210, 205, 14), (110, 205, 14)], tone(PAL['steel'])[0], 1)
    s.box(0, -16, 14, 320, 16, 220, 'steel', order=2)
    face(s, [(14, 0, 28), (306, 0, 28), (306, 0, 222), (14, 0, 222)], 'charcoal', 3)
    for i, (x0, w, col) in enumerate([(36, 150, 'sage'), (60, 190, 'sand'), (60, 120, 'brand'), (36, 170, 'sage'),
                                      (60, 140, 'sand')]):
        z = 192 - i * 34
        face(s, [(x0, 0, z), (x0 + w, 0, z), (x0 + w, 0, z + 12), (x0, 0, z + 12)], col, 4)
    s.shadow(400, 170, 80, 30)
    a, b = s.p(400, 170, 85)
    handle = (f'<path d="M{a+46*s.k:.1f},{b+5*s.k:.1f} c{48*s.k:.1f},{0:.1f} {48*s.k:.1f},{70*s.k:.1f} 0,{70*s.k:.1f}" '
              f'fill="none" stroke="{tone(PAL["cream"])[2]}" stroke-width="{16*s.k:.1f}"/>')
    s.items.append((9, handle))
    s.cyl(400, 170, 0, 48, 100, 'cream', top=tone(PAL['charcoal'])[1], order=10)


def guard(s):
    s.shadow(80, 80, 330, 110)
    R, H, Z = 190, 46, 0
    a, b = s.p(0, 0, Z + H)
    rx, ry = R * C * math.sqrt(2) * s.k, R * S * math.sqrt(2) * s.k
    cid = f'clip{int(a)}'
    lc = tone(PAL['steel'])[2]
    lines = ''
    for u in range(-R, R + 1, 34):
        p1, p2 = s.p(u, -R, Z + H), s.p(u, R, Z + H)
        p3, p4 = s.p(-R, u, Z + H), s.p(R, u, Z + H)
        lines += (f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}"/>'
                  f'<line x1="{p3[0]:.1f}" y1="{p3[1]:.1f}" x2="{p4[0]:.1f}" y2="{p4[1]:.1f}"/>')
    rim = mix(PAL['steel'], '#ffffff', .45)
    extra = (f'<defs><clipPath id="{cid}"><ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{rx:.1f}" ry="{ry:.1f}"/></clipPath></defs>'
             f'<g clip-path="url(#{cid})" stroke="{lc}" stroke-width="{8*s.k:.1f}">{lines}</g>'
             f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{rim}" stroke-width="{14*s.k:.1f}"/>')
    s.cyl(0, 0, Z, R, H, 'steel', top=tone(PAL['steel'])[1], order=0, extra=extra)
    for i, (x, y, col) in enumerate([(-70, -40, 'cream'), (30, -90, 'sage'), (-20, 50, 'brand'), (70, 10, 'cream')]):
        ball(s, x, y, Z + H, 42, col, order=300 + x + y)
    ball(s, 300, 160, 0, 36, 'sand', order=500)
    ball(s, 200, 300, 0, 36, 'sage', order=501)


def search(s):
    s.shadow(150, 150, 320, 110)
    for i in range(5):
        s.box(0, 0, i * 16, 170, 120, 12, 'steel' if i % 2 else 'paper', order=i)
        s.box(0, 190, i * 16, 170, 120, 12, 'sage' if i % 2 else 'paper', order=10 + i)
    lens = mix(PAL['steel'], '#ffffff', .78)
    R = 95
    a, b = s.p(330, 170, 22)
    rx, ry = (R - 18) * C * math.sqrt(2) * s.k, (R - 18) * S * math.sqrt(2) * s.k
    inner = f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{lens}"/>'
    s.box(330 + 70, 170 + 70, 4, 150, 34, 22, 'brand', order=20)
    s.cyl(330, 170, 0, R, 22, 'charcoal', order=21, extra=inner)


def placeholders(s):
    s.shadow(180, 120, 330, 110)
    s.box(0, 0, 0, 380, 250, 44, 'sand', order=0)
    hole = tone(PAL['sand'])[2]
    hole2 = mix(PAL['charcoal'], PAL['sand'], .35)
    slots = [(70 + i * 120, 70 + j * 110) for j in range(2) for i in range(3)]
    for n, (x, y) in enumerate(slots):
        a, b = s.p(x, y, 44)
        rx, ry = 38 * C * math.sqrt(2) * s.k, 38 * S * math.sqrt(2) * s.k
        s.items.append((1, f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{hole2 if n == 4 else hole}"/>'))
    cols = ['cream', 'steel', 'sage', 'cream', None, 'steel']
    for n, ((x, y), col) in enumerate(zip(slots, cols)):
        if col:
            s.cyl(x, y, 44, 32, 60, col, order=300 + x + y)
    x, y = slots[4]
    s.cyl(x, y, 200, 32, 60, 'brand', order=900)


def shelf(s):
    s.shadow(150, 60, 300, 100)
    W, D, Hh = 520, 120, 330
    s.box(0, 0, 0, W, 10, Hh, 'sand', order=0)
    s.box(0, 0, 0, 12, D, Hh, 'sand', order=1)
    rng = [(22, 'steel', 78), (24, 'sage', 70), (18, 'cream', 82), (26, 'steel', 64), (20, 'sand', 76),
           (24, 'sage', 84), (18, 'cream', 68), (22, 'steel', 74), (26, 'cream', 80), (20, 'sage', 66)]
    o = 2
    for lv, z in enumerate([0, 110, 220]):
        s.box(0, 0, z, W, D, 12, 'cream', order=o); o += 1
        x = 20
        k = lv * 3
        while x < W - 40:
            w, col, h = rng[k % len(rng)]
            if lv == 1 and k % len(rng) == 6:
                col = 'brand'
            s.box(x, 14, z + 12, w, 92, h, col, order=o); o += 1
            x += w + 3
            k += 1
    s.box(0, 0, Hh, W, D, 12, 'cream', order=o); o += 1
    s.box(W - 12, 0, 0, 12, D, Hh + 12, 'sand', order=o); o += 1
    s.cyl(420, 60, Hh + 12, 38, 46, 'sage', order=o)


def team(s):
    s.shadow(0, 0, 380, 130)
    for x, y in [(-270, 0), (0, -270)]:
        s.cyl(x, y, 0, 55, 95, 'sand', order=x + y)
    s.cyl(0, 0, 0, 28, 150, 'charcoal', order=0)
    s.cyl(0, 0, 150, 180, 18, 'cream', top='#FFFFFF', order=1)
    face(s, [(-50, -70, 168), (60, -70, 168), (60, 70, 168), (-50, 70, 168)], 'brand', 2)
    face(s, [(-30, -45, 168), (40, -45, 168), (40, -35, 168), (-30, -35, 168)], 'paper', 3)
    face(s, [(-30, -15, 168), (40, -15, 168), (40, -5, 168), (-30, -5, 168)], 'paper', 3)
    face(s, [(-30, 15, 168), (20, 15, 168), (20, 25, 168), (-30, 25, 168)], 'paper', 3)
    for x, y in [(270, 0), (0, 270)]:
        s.cyl(x, y, 0, 55, 95, 'sand', order=x + y)


def worktree(s):
    s.shadow(120, 120, 330, 110)
    s.box(0, 0, 0, 300, 300, 22, 'steel', order=0)
    s.box(60, 60, 22, 90, 90, 90, 'sage', order=1)
    s.box(160, 60, 22, 90, 90, 90, 'cream', order=2)
    s.box(60, 160, 22, 90, 90, 90, 'cream', order=3)
    s.box(110, 110, 112, 90, 90, 90, 'brand', order=4)
    s.shadow(360, -160, 120, 40)
    glass(s, 300, -260, 230, 220, 220, 200, 'steel', order=5, opacity=.32)
    edge = tone(PAL['steel'])[2]
    pts = [s.p(*q) for q in [(300, -40, 230), (520, -40, 230), (520, -260, 230), (520, -260, 430), (300, -260, 430),
                             (300, -40, 430)]]
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + ' Z'
    t1, t2 = s.p(520, -40, 230), s.p(520, -40, 430)
    t3 = s.p(300, -40, 430)
    t4 = s.p(520, -260, 430)
    d += f' M{t1[0]:.1f},{t1[1]:.1f} L{t2[0]:.1f},{t2[1]:.1f} L{t3[0]:.1f},{t3[1]:.1f} M{t2[0]:.1f},{t2[1]:.1f} L{t4[0]:.1f},{t4[1]:.1f}'
    s.items.append((6, f'<path d="{d}" fill="none" stroke="{edge}" stroke-width="{8*s.k:.1f}" stroke-linejoin="round"/>'))


def slots(s):
    s.shadow(200, 130, 360, 110)
    s.box(0, 0, 0, 420, 300, 16, 'sage', order=0)
    for i in range(5):
        y = 35 + i * 50
        s.box(30, y, 16, 360, 20, 14, 'charcoal', order=1 + i * 10)
        if i < 3:
            s.box(40, y + 2, 30, 340, 16, 100, 'brand' if i == 2 else 'steel', order=2 + i * 10)
            chip = tone(PAL['charcoal'])[1]
            for c in range(5):
                x = 60 + c * 64
                face(s, [(x, y + 18, 55), (x + 44, y + 18, 55), (x + 44, y + 18, 100), (x, y + 18, 100)], chip, 3 + i * 10)


SCENES = {
    'agent-orchestration-solo-dev': agents,
    'ai-training-after-the-classroom': training,
    'an-image-is-not-a-deployment-contract': contract,
    'ci-refactoring-reference-to-reality': ci,
    'deleting-with-discipline': deleting,
    'developer-experience-and-ai-practice': devexp,
    'finch-guard-false-positives': guard,
    'finch-hybrid-search-rrf': search,
    'finch-numbers-through-placeholders': placeholders,
    'from-llm-wiki-to-personal-agent': shelf,
    'from-solo-agents-to-team-development': team,
    'janus-dropping-worktree-isolation': worktree,
    'janus-model-slots-five-to-three': slots,
}

if __name__ == '__main__':
    for name, fn in SCENES.items():
        render(fn, name)
