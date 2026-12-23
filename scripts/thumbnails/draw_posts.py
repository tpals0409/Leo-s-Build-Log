import sys
from draw_2 import render


def first_slice(s):
    s.shadow(120, 160, 300, 120)
    for i in range(5):
        s.box(0, i * 66, 0, 240, 60, 200, 'sand' if i % 2 == 0 else 'cream', order=i)
    s.shadow(400, -60, 140, 60)
    s.box(330, -120, 0, 240, 60, 200, 'brand', order=10)


def movements(s):
    s.shadow(-60, 60, 260, 100)
    for i, (x, y, z) in enumerate([(-200, 0, 0), (-90, 0, 0), (-200, 110, 0), (-145, 55, 100)]):
        s.box(x, y, z, 100, 100, 100, 'cream', order=i)
    s.box(-90, 110, 0, 100, 100, 100, 'cream', order=4)
    s.box(-55, 160, 40, 30, 6, 40, 'brand', order=5)
    s.shadow(200, -60, 150, 60)
    for i in range(7):
        s.box(130, -140, i * 14, 150, 190, 10, 'paper' if i % 2 == 0 else 'sand', order=10 + i)


def magnifiers(s):
    s.shadow(0, 0, 300, 110)
    s.box(120, 120, 0, 220, 50, 40, 'charcoal', order=0)
    s.cyl(0, 0, 0, 200, 34, 'steel', top='#E7D1B5', order=1)
    s.cyl(0, 0, 34, 170, 2, 'paper', top='#FFFFFF', order=2)
    s.box(30, 30, 36, 130, 26, 20, 'sand', order=3)
    s.cyl(-30, -30, 36, 70, 18, 'brand', top='#F6EBDD', order=4)


def ship_queue(s):
    s.shadow(-80, 40, 250, 100)
    s.box(-240, -60, 0, 300, 220, 16, 'sand', order=0)
    s.box(-240, -60, 16, 300, 14, 30, 'sand', order=1)
    s.box(-240, 146, 16, 300, 14, 30, 'sand', order=2)
    for i in range(6):
        s.box(-215 + i * 4, -30, 16 + i * 10, 240, 160, 6, 'paper' if i % 2 == 0 else 'cream', order=3 + i)
    s.shadow(220, -120, 120, 50)
    s.box(150, -190, 0, 140, 140, 60, 'charcoal', order=20)
    s.cyl(220, -120, 60, 46, 30, 'brand', order=21)


def toggle(s):
    s.shadow(60, 60, 330, 120)
    s.box(-200, -100, 0, 440, 200, 30, 'charcoal', order=0)
    s.cyl(-100, 0, 30, 62, 16, 'cream', order=1)
    s.box(-100, -62, 30, 240, 124, 16, 'cream', order=2)
    s.cyl(140, 0, 30, 62, 16, 'cream', order=3)
    s.cyl(140, 0, 46, 48, 36, 'brand', order=4)
    s.shadow(-330, 150, 130, 55)
    for i in range(5):
        s.box(-420, 60, i * 12, 130, 170, 8, 'paper' if i % 2 == 0 else 'sand', order=10 + i)


def test_sheet(s):
    s.shadow(-80, 40, 300, 115)
    s.box(-270, -160, 0, 320, 390, 14, 'sand', order=0)
    s.box(-250, -140, 14, 280, 350, 6, 'paper', order=1)
    for i in range(4):
        s.box(-225, -105 + i * 80, 20, 150, 28, 6, 'cream', order=2 + i)
        if i != 2:
            s.box(-50, -105 + i * 80, 20, 54, 28, 6, 'sand', order=6 + i)
    s.box(-50, 55, 20, 54, 28, 24, 'brand', order=12)
    s.shadow(260, -30, 150, 62)
    s.box(180, -150, 0, 110, 110, 150, 'charcoal', order=20)
    s.box(180, 20, 0, 110, 110, 150, 'steel', order=21)


def human_window(s):
    s.shadow(20, 20, 380, 150)
    s.box(-300, -210, 0, 640, 440, 18, 'charcoal', order=0)
    s.box(-280, -190, 18, 130, 400, 14, 'steel', order=1)
    for i in range(4):
        s.box(-262, -165 + i * 62, 32, 94, 34, 6, 'cream', order=2 + i)
    s.box(-130, -190, 18, 450, 400, 8, 'paper', order=10)
    for c in range(3):
        for r in range((3, 2, 3)[c]):
            if (c, r) != (1, 1):
                s.box(-108 + c * 142, -165 + r * 122, 26, 120, 96, 14, 'sand' if (c + r) % 2 else 'cream', order=11 + c + r)
    s.box(34, -43, 26, 120, 96, 60, 'brand', order=13.5)


SCENES = {
    'paseo-more-ui-for-humans': human_window,
    'pick-only-judgments-to-a-decision-model': toggle,
    'start-with-one-clickable-slice': first_slice,
    'inventory-as-movements': movements,
    'verifying-the-verifier': magnifiers,
    'agents-shipping-every-fix': ship_queue,
    'same-test-sheet-after-rule-changes': test_sheet,
}

if __name__ == '__main__':
    for name in (sys.argv[1:] or SCENES):
        render(name, SCENES[name])
