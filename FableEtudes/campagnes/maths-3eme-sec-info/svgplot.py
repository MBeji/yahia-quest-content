"""Figures SVG exactes pour les cours et questions (style du corpus). Usage :
from svgplot import Repere
r = Repere(-3, 4, -2, 5, w=300, h=210, title="Parabole de sommet (1 ; -1)")
r.courbe(lambda x: x*x-2*x, -1, 3); r.point(1, -1, "S"); r.droite(1, 0, couleur="#b45309"); r.pointilles(1,0,1,-1)
print(r.svg())
Repère plan : axes, graduations, courbes (coupées hors cadre et aux trous), points pleins ou vides,
segments, vecteurs, arcs, textes. Coordonnées mathématiques partout."""
import math, html
V, O, B, N = "#0f6e56", "#b45309", "#1d4ed8", "#0f172a"
def f1(v):
    s = f"{v:.1f}"; return s[:-2] if s.endswith(".0") else s
class Repere:
    def __init__(s, x0, x1, y0, y1, w=300, h=210, title="", axes=True, orthonorme=False, grads_x=None, grads_y=None, m=16):
        s.x0, s.x1, s.y0, s.y1, s.w, s.h, s.m = x0, x1, y0, y1, w, h, m
        s.sx = (w-2*m)/(x1-x0); s.sy = (h-2*m)/(y1-y0)
        if orthonorme:
            k = min(s.sx, s.sy); s.sx = s.sy = k
            s.w = w = k*(x1-x0)+2*m; s.h = h = k*(y1-y0)+2*m
        s.e = []; s.title = title
        if axes: s._axes(grads_x, grads_y)
    def X(s, x): return s.m+(x-s.x0)*s.sx
    def Y(s, y): return s.h-s.m-(y-s.y0)*s.sy
    def ligne(s, x1, y1, x2, y2, c=N, e=1.6, tirets=False):
        d = ' stroke-dasharray="4 3"' if tirets else ''
        s.e.append(f'<line x1="{f1(s.X(x1))}" y1="{f1(s.Y(y1))}" x2="{f1(s.X(x2))}" y2="{f1(s.Y(y2))}" stroke="{c}" stroke-width="{e}"{d}/>')
    segment = ligne
    def pointilles(s, x1, y1, x2, y2, c="#475569"): s.ligne(x1, y1, x2, y2, c, 1.2, True)
    def texte(s, x, y, t, dx=0, dy=0, c=N, a="middle", t_=11):
        s.e.append(f'<text x="{f1(s.X(x)+dx)}" y="{f1(s.Y(y)+dy)}" text-anchor="{a}" font-size="{t_}" font-weight="700" fill="{c}" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">{html.escape(t)}</text>')
    def _axes(s, gx, gy):
        oy = min(max(0, s.y0), s.y1); ox = min(max(0, s.x0), s.x1)
        s.ligne(s.x0, oy, s.x1, oy); s.ligne(ox, s.y0, ox, s.y1)
        a, b = s.X(s.x1), s.Y(oy); s.e.append(f'<polygon points="{f1(a)},{f1(b)} {f1(a-7)},{f1(b-3.5)} {f1(a-7)},{f1(b+3.5)}" fill="{N}"/>')
        a, b = s.X(ox), s.Y(s.y1); s.e.append(f'<polygon points="{f1(a)},{f1(b)} {f1(a-3.5)},{f1(b+7)} {f1(a+3.5)},{f1(b+7)}" fill="{N}"/>')
        for g in (gx if gx is not None else [i for i in range(math.ceil(s.x0), math.floor(s.x1)+1) if i and i < s.x1]):
            v, t = g if isinstance(g, tuple) else (g, str(g).replace("-", "−").replace(".", ","))
            s.e.append(f'<line x1="{f1(s.X(v))}" y1="{f1(s.Y(oy)-3)}" x2="{f1(s.X(v))}" y2="{f1(s.Y(oy)+3)}" stroke="{N}" stroke-width="1.3"/>'); s.texte(v, oy, t, 0, 14)
        for g in (gy if gy is not None else [i for i in range(math.ceil(s.y0), math.floor(s.y1)+1) if i and i < s.y1]):
            v, t = g if isinstance(g, tuple) else (g, str(g).replace("-", "−").replace(".", ","))
            s.e.append(f'<line x1="{f1(s.X(ox)-3)}" y1="{f1(s.Y(v))}" x2="{f1(s.X(ox)+3)}" y2="{f1(s.Y(v))}" stroke="{N}" stroke-width="1.3"/>'); s.texte(ox, v, t, -6, 4, a="end")
        s.texte(s.x1, oy, "x", -4, -7, a="end", t_=12); s.texte(ox, s.y1, "y", 8, 8, a="start", t_=12)
    def courbe(s, f, a, b, c=V, n=60, e=2.6, tirets=False):
        run, runs = [], []
        for i in range(n+1):
            x = a+(b-a)*i/n
            try: y = f(x)
            except (ZeroDivisionError, ValueError): y = None
            if y is None or not (s.y0-1e-9 <= y <= s.y1+1e-9):
                if len(run) > 1: runs.append(run)
                run = []
            else: run.append(f"{f1(s.X(x))},{f1(s.Y(y))}")
        if len(run) > 1: runs.append(run)
        d = ' stroke-dasharray="6 4"' if tirets else ''
        for r in runs: s.e.append(f'<polyline points="{" ".join(r)}" fill="none" stroke="{c}" stroke-width="{e}" stroke-linejoin="round" stroke-linecap="round"{d}/>')
    def droite(s, a, b, couleur=O, tirets=False):
        "y = ax + b, coupée au cadre"
        s.courbe(lambda x: a*x+b, s.x0, s.x1, couleur, 200, 1.8, tirets)
    def point(s, x, y, nom="", dx=8, dy=-8, plein=True, c=V, r=4):
        s.e.append(f'<circle cx="{f1(s.X(x))}" cy="{f1(s.Y(y))}" r="{r}" fill="{c if plein else "#ffffff"}" stroke="{c if not plein else N}" stroke-width="{2.3 if not plein else 1}"/>')
        if nom: s.texte(x, y, nom, dx, dy, a="start" if dx >= 0 else "end", t_=13)
    def vecteur(s, x1, y1, x2, y2, c=B, nom=""):
        s.ligne(x1, y1, x2, y2, c, 2.4)
        X1, Y1, X2, Y2 = s.X(x1), s.Y(y1), s.X(x2), s.Y(y2); L = math.hypot(X2-X1, Y2-Y1); u, v = (X2-X1)/L, (Y2-Y1)/L
        s.e.append(f'<polygon points="{f1(X2)},{f1(Y2)} {f1(X2-9*u+4*v)},{f1(Y2-9*v-4*u)} {f1(X2-9*u-4*v)},{f1(Y2-9*v+4*u)}" fill="{c}"/>')
        if nom: s.texte((x1+x2)/2, (y1+y2)/2, nom, 10*v, -10*u, c, t_=13)
    def polygone(s, pts, c=V, fond="none", e=2):
        s.e.append(f'<polygon points="{" ".join(f"{f1(s.X(x))},{f1(s.Y(y))}" for x, y in pts)}" fill="{fond}" stroke="{c}" stroke-width="{e}" stroke-linejoin="round"/>')
    def arc(s, cx, cy, r, t0, t1, c=O, e=2):
        "arc de cercle, angles en radians"
        n = max(8, int(abs(t1-t0)*14)); p = [(cx+r*math.cos(t0+(t1-t0)*i/n), cy+r*math.sin(t0+(t1-t0)*i/n)) for i in range(n+1)]
        s.e.append(f'<polyline points="{" ".join(f"{f1(s.X(x))},{f1(s.Y(y))}" for x, y in p)}" fill="none" stroke="{c}" stroke-width="{e}"/>')
    def svg(s): return f'<svg viewBox="0 0 {f1(s.w)} {f1(s.h)}"><title>{html.escape(s.title)}</title>{"".join(s.e)}</svg>'
