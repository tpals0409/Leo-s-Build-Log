import math
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
PAL = dict(brand='#F28A3A', cream='#F6EBDD', sand='#E7D1B5', steel='#71829B', sage='#819477', charcoal='#3A3734', paper='#FFFFFF')
def mix(h, t, f):
    a=[int(h[i:i+2],16) for i in (1,3,5)]; b=[int(t[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{round(x+(y-x)*f):02x}' for x,y in zip(a,b))
def tone(h): return mix(h,'#ffffff',.28), h, mix(h,'#1d1b1a',.22)
class Scene:
    def __init__(s, cx=768, cy=560, k=1.0): s.cx, s.cy, s.k, s.items = cx, cy, k, []
    def p(s, x, y, z): return (s.cx+(x-y)*C*s.k, s.cy+((x+y)*S - z)*s.k)
    def poly(s, pts, fill): return '<polygon points="%s" fill="%s"/>' % (' '.join(f'{a:.1f},{b:.1f}' for a,b in (s.p(*q) for q in pts)), fill)
    def box(s, x, y, z, w, d, h, col, order=None):
        t,l,r = tone(PAL.get(col,col))
        g = s.poly([(x,y+d,z),(x+w,y+d,z),(x+w,y+d,z+h),(x,y+d,z+h)], l) + s.poly([(x+w,y,z),(x+w,y+d,z),(x+w,y+d,z+h),(x+w,y,z+h)], r) + s.poly([(x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h)], t)
        s.items.append((order if order is not None else x+y+z, g))
    def cyl(s, x, y, z, r, h, col, top=None, order=None, extra=''):
        t,l,rr = tone(PAL.get(col,col)); k=s.k
        rx, ry = r*C*math.sqrt(2)*k, r*S*math.sqrt(2)*k
        bx, by = s.p(x,y,z); tx, ty = s.p(x,y,z+h)
        gid=f'g{len(s.items)}{int(x)}{int(y)}{int(z)}'
        g = f'<defs><linearGradient id="{gid}" x1="0" x2="1"><stop offset="0" stop-color="{l}"/><stop offset="1" stop-color="{rr}"/></linearGradient></defs>'
        g += f'<path d="M{bx-rx:.1f},{ty:.1f} L{bx-rx:.1f},{by:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {bx+rx:.1f},{by:.1f} L{bx+rx:.1f},{ty:.1f} Z" fill="url(#{gid})"/>'
        g += f'<ellipse cx="{tx:.1f}" cy="{ty:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{top or t}"/>' + extra
        s.items.append((order if order is not None else x+y+z, g))
    def shadow(s, x, y, rx, ry):
        a,b = s.p(x,y,0); s.items.append((-1e9, f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{rx*s.k:.1f}" ry="{ry*s.k:.1f}" fill="#292725" opacity=".10" filter="url(#blur)"/>'))
    def svg(s, bg=('#FFFFFF','#F6EBDD')):
        body=''.join(g for _,g in sorted(s.items,key=lambda t:t[0]))
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1536 1024" width="1536" height="1024"><defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></linearGradient><filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter></defs><rect width="1536" height="1024" fill="url(#bg)"/>{body}</svg>'''
