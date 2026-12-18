# python logo.py : draws the I & S monogram (one mark: a large ampersand, the I threaded through it, the S hooked on its arm) from the licensed font.
# Writes logo/monogram.json (outlines for palace.py), logo/monogram.svg and logo/monogram-small.svg (wider gaps, for browser tabs). Needs shapely and fonttools.
import json, os, sys; sys.path[:0] = [p for p in [os.environ.get('LIBS')] if p]; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon; from shapely.ops import unary_union; from shapely import affinity as A
F=TTFont('fonts/u.ttf'); gs=F.getGlyphSet(); cm=F.getBestCmap()
def glyph(ch):
    p=DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(p); C=[];c=[]
    for op,a in p.value:
        if op=='moveTo': c=[a[0]]
        elif op=='lineTo': c.append(a[0])
        elif op=='curveTo':
            p0=c[-1]
            for i in range(1,25):
                t=i/24;u=1-t; c.append(tuple(u**3*p0[k]+3*u*u*t*a[0][k]+3*u*t*t*a[1][k]+t**3*a[2][k] for k in(0,1)))
        elif op=='qCurveTo':
            pts=list(a); 
            for i in range(len(pts)-1):
                q=pts[i]; e=pts[i+1] if i==len(pts)-2 else tuple((pts[i][k]+pts[i+1][k])/2 for k in(0,1)); p0=c[-1]
                for j in range(1,17):
                    t=j/16;u=1-t;c.append(tuple(u*u*p0[k]+2*u*t*q[k]+t*t*e[k] for k in(0,1)))
        elif op in('closePath','endPath'): C.append(c)
    r=Polygon()
    for q in C: r=r.symmetric_difference(Polygon(q).buffer(0))
    x0,y0,x1,y1=r.bounds; return A.translate(r,-(x0+x1)/2,-(y0+y1)/2)
G={c:glyph(c) for c in '&IS'}
def put(c,h,x=0,y=0,fat=0,sx=1):
    g=G[c]; s=h/(g.bounds[3]-g.bounds[1]); return A.translate(A.scale(g,s*sx,s,origin=(0,0)).buffer(fat),x,y)
def over(a, b, gap, least): # a lies on top, with a thin gap round it; small loose bits of b go
    b = b.difference(a.buffer(gap)); return unary_union([g for g in getattr(b, 'geoms', [b]) if g.area > least])
def mark(gap=1.2, fat=0):
    e, i, s = put('&', 100, fat=fat), put('I', 122, -25, 0, fat, .72), put('S', 90, 41, 1, fat); i = over(e, i, gap, 2); return [e, i, over(e, over(i, s, gap, 60), gap, 60)]
def rings(G): return [[(round(x, 3), round(y, 3)) for x, y in r.coords[:-1]] for g in G for p in getattr(g, 'geoms', [g]) for r in (p.exterior, *p.interiors)]
def svg(G, f):
    x0, y0, x1, y1 = unary_union(G).bounds; d = ''.join('M' + 'L'.join(f'{x:.2f} {-y:.2f}' for x, y in r) + 'Z' for r in rings(G)); open(f, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {-y1:.2f} {x1 - x0:.2f} {y1 - y0:.2f}"><path fill="#A8752F" fill-rule="evenodd" d="{d}"/></svg>')
M = mark(2.4); json.dump(rings(M), open('logo/monogram.json', 'w')); svg(mark(1.5), 'logo/monogram.svg'); svg(mark(3, .6), 'logo/monogram-small.svg'); print(unary_union(M).bounds)
