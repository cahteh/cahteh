"""plate: an engraved seascape for the cahteh profile.

Every tone is a line that swells and tapers, as a burin cuts it: each line is a
filled ribbon whose width follows the light. The moon, its path on the water and
the clouds are where the lines thin to nothing. Pure SVG, CSS motion.

    python3 art/plate.py   ->  assets/plate.svg
"""
import math, os, random

W, H = 1000, 274
X0, X1, Y0, Y1 = 38, 962, 38, 234          # image window
HZ = 136                                     # horizon
MOON = (742, 78, 17)
INK, PAPER = "#1d1a15", "#ebe5d6"
rnd = random.Random(4)

def smooth(e0, e1, v):
    t = min(1, max(0, (v - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)

def hashn(i, j):                             # stable noise in 0..1
    return (math.sin(i * 127.1 + j * 311.7) * 43758.5453) % 1

def ribbon(pts):
    """pts: [(x, y, half_width)] -> closed path of a tapering line."""
    top = " L".join(f"{x:.1f},{y - h:.2f}" for x, y, h in pts)
    bot = " L".join(f"{x:.1f},{y + h:.2f}" for x, y, h in reversed(pts))
    return f"M{top} L{bot}Z"

def make_clouds():
    out = []
    for cx, base, width, tall in ((200, 92, 230, 34), (575, 70, 180, 24), (905, 112, 120, 16)):
        n = 5
        for i in range(n):
            t = i / (n - 1)
            r = tall * (0.5 + 0.5 * math.sin(math.pi * (0.15 + 0.7 * t))) * rnd.uniform(.85, 1.05)
            out.append((cx - width * .38 + width * .76 * t, base - r * 0.55, r, base))
        out.append((cx, base - tall * .15, width * .5, base))     # the body
    return out
CLOUDS = make_clouds()

def cloud(x, y):
    """-> how much a point is cloud, with lower parts left in shade."""
    v = 0
    for cx, cy, r, base in CLOUDS:
        if y > base + 1:
            continue
        inside = 1 - smooth(r * 0.82, r, math.hypot(x - cx, (y - cy) * (1.25 if r < 60 else 4.5)))
        shade = smooth(base - r * 0.9, base, y)
        v = max(v, inside * (1 - 0.65 * shade))
    return v

def sky():
    out, y = [], Y0 + 1
    mx, my, mr = MOON
    while y < HZ - 2:
        depth = (HZ - y) / (HZ - Y0)
        base = 0.18 + 0.62 * depth ** 1.4
        pts = []
        for x in range(X0, X1 + 9, 8):
            d = math.hypot(x - mx, y - my)
            h = base * smooth(mr + 1, mr + 70, d) * (1 - cloud(x, y))
            h *= 0.9 + 0.2 * hashn(x // 8, int(y * 10))
            pts.append((x, y, h))
        out.append(ribbon(pts))
        y += 2.5
    return out

def sea():
    out, n = [], 34
    mx = MOON[0]
    for i in range(1, n + 1):
        t = i / n
        y = HZ + (Y1 - HZ) * t ** 1.55
        amp, k = 0.5 + 3.2 * t, 1 / (6 + 30 * t)
        base = 0.22 + 0.85 * t ** 1.2
        ph = rnd.uniform(0, 6.3)
        pts = []
        for x in range(X0 - 10, X1 + 11, 6):
            s = math.sin(x * k + ph) + 0.4 * math.sin(x * k * 2.3 + ph * 1.7)
            slope = math.cos(x * k + ph)
            glow = math.exp(-((x - mx) / (14 + 70 * t)) ** 2)
            glint = glow * (hashn(x // 7, i) > 0.35)
            shade = math.exp(-((x - 380) / 70) ** 2) * math.exp(-((y - 166) / 9) ** 2)
            wake = 0
            if 430 < x < 640:
                wake = math.exp(-((y - (162 + (x - 430) * .07)) / 2.2) ** 2) * (1 - (x - 430) / 210)
            h = base * (0.55 + 0.45 * slope) * (1 - 0.95 * glint) * (1 - 0.8 * wake) + 0.45 * shade
            pts.append((x, y + amp * s, max(0.0, h)))
        delay = -rnd.uniform(0, 9)
        out.append(f'<path class="sw" style="animation-delay:{delay:.1f}s" d="{ribbon(pts)}"/>')
    return out

SHIP = """
  <g class="ship">
    <path class="hull" d="M-96,-22 L-70,-15 Q-60,-9 -52,-8 L46,-8 Q56,-12 60,-24 L66,-24 L64,-14 Q60,2 40,6 L-44,6 Q-62,2 -70,-12 Z"/>
    <path d="M-52,-8 L46,-8" stroke-width=".7"/>
    <path d="M-44,-2 L40,-2" stroke-width=".4"/>
    <g stroke-width=".5" fill="none">
      <path d="M-96,-22 L-30,-86 M-96,-22 L-30,-62 M-30,-92 L0,-104 M0,-104 L30,-84 M30,-84 L62,-24 M-30,-92 L-70,-15 M0,-104 L-52,-8"/>
    </g>
    <g stroke-width="1.1"><path d="M-30,-8 V-94 M0,-8 V-108 M30,-8 V-88 M-96,-22 L-70,-15"/></g>
    <g class="sail">
      <path d="M-46,-84 Q-30,-82 -14,-84 L-12,-70 Q-30,-66 -48,-70 Z"/>
      <path d="M-50,-66 Q-30,-63 -10,-66 L-8,-50 Q-30,-45 -52,-50 Z"/>
      <path d="M-54,-46 Q-30,-42 -6,-46 L-4,-28 Q-30,-22 -56,-28 Z"/>
      <path d="M-15,-98 Q0,-96 15,-98 L16,-86 Q0,-82 -16,-86 Z"/>
      <path d="M-19,-82 Q0,-79 19,-82 L21,-66 Q0,-61 -21,-66 Z"/>
      <path d="M-23,-62 Q0,-58 23,-62 L25,-44 Q0,-38 -25,-44 Z"/>
      <path d="M-27,-40 Q0,-36 27,-40 L29,-22 Q0,-16 -29,-22 Z"/>
      <path d="M18,-80 Q30,-78 42,-80 L43,-68 Q30,-64 17,-68 Z"/>
      <path d="M15,-64 Q30,-61 45,-64 L46,-50 Q30,-46 14,-50 Z"/>
      <path d="M12,-46 Q30,-43 48,-46 L50,-30 Q30,-25 10,-30 Z"/>
      <path d="M-90,-26 L-34,-84 Q-50,-50 -58,-30 Z"/>
      <path d="M33,-80 L58,-28 Q46,-34 34,-30 Z"/>
    </g>
    <path class="flag" d="M0,-108 l12,2.5 l-12,2.5 z"/>
  </g>"""

def braid(x0, y0, x1, y1, amp=4.2, lam=22, wide=3.6, inner=1.9):
    """two strands woven over and under: Celtic interlace, or a laid rope"""
    horiz = y0 == y1
    L = (x1 - x0) if horiz else (y1 - y0)
    at = lambda u, o: (f"{x0 + u:.1f},{y0 + o:.2f}" if horiz else f"{x0 + o:.2f},{y0 + u:.1f}")
    layers = ([], [])
    for n in range(int(L / (lam / 2)) + 2):
        c = n * lam / 2
        for sign in (1, -1):
            pts = [at(u, sign * amp * math.sin(2 * math.pi * u / lam))
                   for u in (min(L, max(0, c - lam / 4 + i * lam / 20)) for i in range(11))]
            over = (n % 2 == 0) == (sign == 1)
            layers[over].append("M" + " L".join(pts))
    out = ""
    for paths in layers:
        d = " ".join(paths)
        out += (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{wide}"/>'
                f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="{inner}"/>'
                f'<path d="{d}" fill="none" stroke="{INK}" stroke-width=".25" opacity=".6"/>')
    return out

def compass(cx, cy, R):
    """an eight-point rose, each point split into light and shade"""
    out = [f'<circle cx="{cx}" cy="{cy}" r="{R + 2.5}" fill="{PAPER}" stroke="{INK}" stroke-width=".7"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{R * .62:.1f}" fill="none" stroke="{INK}" stroke-width=".3"/>']
    for i in range(8):
        a = math.pi / 4 * i - math.pi / 2
        r, w = (R, R * .2) if i % 2 == 0 else (R * .62, R * .14)
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        l = (cx + w * math.cos(a - math.pi / 2), cy + w * math.sin(a - math.pi / 2))
        rt = (cx + w * math.cos(a + math.pi / 2), cy + w * math.sin(a + math.pi / 2))
        f = lambda q: f"{q[0]:.2f},{q[1]:.2f}"
        out.append(f'<path d="M{cx},{cy} L{f(l)} L{f(tip)} Z" fill="{PAPER}" stroke="{INK}" stroke-width=".4"/>')
        out.append(f'<path d="M{cx},{cy} L{f(rt)} L{f(tip)} Z" fill="{INK}" stroke="{INK}" stroke-width=".4"/>')
    out.append(f'<circle cx="{cx}" cy="{cy - R - .2:.1f}" r=".9" fill="{INK}"/>')
    return "".join(out)

def rosette(cx, cy, R, petals=9, strands=6):
    d = []
    for ring, (lo, hi, m) in enumerate(((0.62, 1.0, petals), (0.3, 0.6, petals // 2 + 1))):
        for k in range(strands):
            ph = 2 * math.pi * k / strands
            pts = []
            for i in range(241):
                t = 2 * math.pi * i / 240
                r = R * (lo + (hi - lo) * (0.5 + 0.5 * math.sin(m * t + ph * (1 if ring else 1.5))))
                pts.append(f"{cx + r * math.cos(t):.2f},{cy + r * math.sin(t):.2f}")
            d.append("M" + " L".join(pts) + "Z")
    return (f'<circle cx="{cx}" cy="{cy}" r="{R + 2.5}" fill="{PAPER}" stroke="{INK}" stroke-width=".7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R + 1}" fill="none" stroke="{INK}" stroke-width=".3"/>'
            f'<path d="{" ".join(d)}" fill="none" stroke="{INK}" stroke-width=".32"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R * .14:.1f}" fill="{INK}"/>')

def headland():
    pts = " L".join(f"{x},{HZ - 9 * math.sin(math.pi * (x - X0) / 150) ** .6 - 2 * math.sin(x / 7):.1f}" for x in range(X0, X0 + 151, 3))
    lx, ly = X0 + 62, HZ - 12
    rays = "".join(f'<path d="M{lx},{ly - 13} l{dx},{dy}" stroke="{INK}" stroke-width=".3" opacity=".7"/>'
                   for dx, dy in ((-34, -6), (-30, 3), (36, -7), (32, 2), (-20, -12), (22, -12)))
    return (f'<path d="M{X0},{HZ + .5} L{pts} L{X0 + 150},{HZ + .5} Z" fill="url(#cross)" stroke="{INK}" stroke-width=".5"/>'
            f'<path d="M{lx - 2.5},{ly} L{lx - 1.5},{ly - 12} L{lx + 1.5},{ly - 12} L{lx + 2.5},{ly} Z" fill="{PAPER}" stroke="{INK}" stroke-width=".6"/>'
            f'<circle cx="{lx}" cy="{ly - 13.5}" r="1.4" fill="{PAPER}" stroke="{INK}" stroke-width=".5"/>{rays}')

def whale(x, y, k=1.7):
    """a white whale near the horizon: a back, a spout, now and then a fluke"""
    return f'''<g transform="translate({x},{y}) scale({k})" stroke="{INK}" stroke-linecap="round">
    <path class="spout" d="M-4,-2.6 q-1.2,-2.6 -3.2,-3.6 M-4,-2.6 q0,-3 .2,-4.6 M-4,-2.6 q1.2,-2.6 3.2,-3.4" fill="none" stroke-width=".28"/>
    <path d="M-8,.4 Q-5,-2.9 1,-2.4 Q5.5,-1.8 8,.4 Z" fill="{PAPER}" stroke-width=".35"/>
    <path d="M-3,-.4 Q0,-1.2 3,-.6" fill="none" stroke-width=".2"/>
    <g class="fluke"><path d="M14,.4 L14,-2.4 M14,-2.2 Q11.6,-2.8 10.6,-4.6 Q12.6,-3.6 14,-3.4 Q15.4,-3.6 17.4,-4.6 Q16.4,-2.8 14,-2.2 Z" fill="{PAPER}" stroke-width=".3"/></g>
  </g>'''

def gulls():
    g = []
    for x, y, s in ((250, 118, 1), (278, 110, .8), (640, 120, .7)):
        g.append(f'<path class="gull" d="M{x},{y} q{4*s},{-4*s} {8*s},0 q{4*s},{-4*s} {8*s},0"/>')
    return "".join(g)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="An engraved seascape: a three-masted ship under a moon, its light on the water, and far off, a white whale">
<style>
  .sw {{ animation: sw 9s ease-in-out infinite alternate; }}
  @keyframes sw {{ from {{ transform: translate(-2px, .5px) }} to {{ transform: translate(2px, -.5px) }} }}
  .ship {{ animation: ride 10s ease-in-out infinite; transform-origin: 0 4px; }}
  @keyframes ride {{ 0%,100% {{ transform: rotate(-1.1deg) }} 50% {{ transform: translateY(1px) rotate(1.1deg) }} }}
  .flag {{ transform-box: fill-box; transform-origin: 0 50%; animation: flag 3s ease-in-out infinite alternate; }}
  @keyframes flag {{ to {{ transform: scaleX(.75) skewY(4deg) }} }}
  .gull {{ fill: none; stroke: {INK}; stroke-width: .7; stroke-linecap: round; animation: gull 6s ease-in-out infinite alternate; }}
  @keyframes gull {{ to {{ transform: translate(5px, -3px) }} }}
  .spout {{ animation: spout 24s ease-out infinite; }}
  @keyframes spout {{ 0%,62%,100% {{ opacity: 0 }} 66% {{ opacity: 1 }} 80% {{ opacity: 0 }} }}
  .fluke {{ animation: fluke 24s ease-in-out infinite; }}
  @keyframes fluke {{ 0%,78%,100% {{ transform: translateY(5px); opacity: 0 }} 84%,90% {{ transform: translateY(0); opacity: 1 }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<defs>
  <pattern id="cross" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
    <rect width="2.4" height="2.4" fill="{PAPER}"/><path d="M0,1.2 H2.4" stroke="{INK}" stroke-width="1.5"/>
    <path d="M1.2,0 V2.4" stroke="{INK}" stroke-width=".6"/></pattern>
  <pattern id="fine" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(80)">
    <rect width="3" height="3" fill="{PAPER}"/><path d="M0,1.5 H3" stroke="{INK}" stroke-width=".45"/></pattern>
  <radialGradient id="foxing" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="{PAPER}"/><stop offset="1" stop-color="#d9d0bb"/></radialGradient>
  <pattern id="diag" width="3.2" height="3.2" patternUnits="userSpaceOnUse" patternTransform="rotate(-22)">
    <path d="M0,1.6 H3.2" stroke="{INK}" stroke-width=".55"/></pattern>
  <linearGradient id="zen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".33" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <radialGradient id="halo"><stop offset=".25" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
  <mask id="zmask"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#zen)"/>
    <circle cx="{MOON[0]}" cy="{MOON[1]}" r="110" fill="url(#halo)"/>
    {"".join(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r * 1.05:.1f}" fill="#000"/>' for cx, cy, r, _ in CLOUDS)}</mask>
  <clipPath id="win"><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}"/></clipPath>
</defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#foxing)"/>
<g clip-path="url(#win)" fill="{INK}">
  {''.join(f'<path d="{d}"/>' for d in sky())}
  <rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{HZ - Y0}" fill="url(#diag)" mask="url(#zmask)"/>
  <circle cx="{MOON[0]}" cy="{MOON[1]}" r="{MOON[2]}" fill="none" stroke="{INK}" stroke-width=".5"/>
  <circle cx="{MOON[0]}" cy="{MOON[1]}" r="{MOON[2] + 5}" fill="none" stroke="{INK}" stroke-width=".25" stroke-dasharray="1 2.4"/>
  {headland()}
  {gulls()}
  {''.join(sea())}
  {whale(884, HZ + 3.2)}
  <g transform="translate(380,160) scale(.86)" stroke="{INK}" stroke-linejoin="round">
    <g class="ship-wrap">{SHIP.replace('class="hull"', 'class="hull" fill="url(#cross)" stroke-width="1"').replace('<g class="sail">', '<g class="sail" fill="url(#fine)" stroke-width=".8">').replace('class="flag"', f'class="flag" fill="{INK}"')}</g>
  </g>
</g>
<rect x="{X0 - 1.5}" y="{Y0 - 1.5}" width="{X1 - X0 + 3}" height="{Y1 - Y0 + 3}" fill="none" stroke="{INK}" stroke-width=".5"/>
<rect x="{X0 - 5}" y="{Y0 - 5}" width="{X1 - X0 + 10}" height="{Y1 - Y0 + 10}" fill="none" stroke="{INK}" stroke-width="1.2"/>
<rect x="9" y="9" width="{W - 18}" height="{H - 18}" fill="none" stroke="{INK}" stroke-width="1.5"/>
<rect x="12.5" y="12.5" width="{W - 25}" height="{H - 25}" fill="none" stroke="{INK}" stroke-width=".4"/>
<rect x="27.5" y="27.5" width="{W - 55}" height="{H - 55}" fill="none" stroke="{INK}" stroke-width=".4"/>
{braid(20, 20, W - 20, 20)}{braid(20, H - 20, W - 20, H - 20)}
{braid(20, 20, 20, H - 20)}{braid(W - 20, 20, W - 20, H - 20)}
{rosette(20, 20, 14)}{rosette(W - 20, 20, 14)}{rosette(20, H - 20, 14)}{rosette(W - 20, H - 20, 14)}
{compass(W / 2, 20, 11)}{rosette(W / 2, H - 20, 9, 7, 5)}{rosette(20, H / 2, 9, 7, 5)}{rosette(W - 20, H / 2, 9, 7, 5)}
</svg>
"""
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "plate.svg")
open(out, "w").write(svg)
print(len(svg) // 1024, "KB")
