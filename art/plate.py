"""plate: an engraved seascape for the cahteh profile.

Every tone is a line that swells and tapers, as a burin cuts it: each line is a
filled ribbon whose width follows the light. The moon, its path on the water and
the clouds are where the lines thin to nothing. Pure SVG, CSS motion.

    python3 art/plate.py   ->  assets/plate.svg
"""
import math, os, random

W, H = 1000, 250
X0, X1, Y0, Y1 = 26, 974, 24, 204          # image window
HZ = 122                                     # horizon
MOON = (742, 66, 17)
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

CLOUDS = [(180, 52, 120, 9), (330, 78, 90, 6), (620, 40, 110, 7), (880, 92, 80, 5), (520, 98, 70, 4)]

def cloud(x, y):
    v = 0
    for cx, cy, rx, ry in CLOUDS:
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        d -= 0.25 * math.sin(x / 13 + cy)            # ragged edges
        v = max(v, 1 - smooth(0.6, 1.0, d))
    return v

def sky():
    out, y = [], Y0 + 1
    mx, my, mr = MOON
    while y < HZ - 2:
        depth = (HZ - y) / (HZ - Y0)
        base = 0.18 + 0.62 * depth ** 1.4
        pts = []
        for x in range(X0, X1 + 1, 8):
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
            shade = math.exp(-((x - 375) / 95) ** 2) * math.exp(-((y - 150) / 12) ** 2)
            h = base * (0.55 + 0.45 * slope) * (1 - 0.95 * glint) + 0.5 * shade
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

def gulls():
    g = []
    for x, y, s in ((170, 96, 1), (198, 88, .8), (612, 104, .7)):
        g.append(f'<path class="gull" d="M{x},{y} q{4*s},{-4*s} {8*s},0 q{4*s},{-4*s} {8*s},0"/>')
    return "".join(g)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="An engraved seascape: a three-masted ship under a moon, its light on the water">
<style>
  .sw {{ animation: sw 9s ease-in-out infinite alternate; }}
  @keyframes sw {{ from {{ transform: translate(-2px, .5px) }} to {{ transform: translate(2px, -.5px) }} }}
  .ship {{ animation: ride 10s ease-in-out infinite; transform-origin: 0 4px; }}
  @keyframes ride {{ 0%,100% {{ transform: rotate(-1.1deg) }} 50% {{ transform: translateY(1px) rotate(1.1deg) }} }}
  .flag {{ transform-box: fill-box; transform-origin: 0 50%; animation: flag 3s ease-in-out infinite alternate; }}
  @keyframes flag {{ to {{ transform: scaleX(.75) skewY(4deg) }} }}
  .gull {{ fill: none; stroke: {INK}; stroke-width: .7; stroke-linecap: round; animation: gull 6s ease-in-out infinite alternate; }}
  @keyframes gull {{ to {{ transform: translate(5px, -3px) }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<defs>
  <pattern id="cross" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
    <rect width="2.4" height="2.4" fill="{PAPER}"/><path d="M0,1.2 H2.4" stroke="{INK}" stroke-width="1.5"/>
    <path d="M1.2,0 V2.4" stroke="{INK}" stroke-width=".6"/></pattern>
  <pattern id="fine" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(80)">
    <rect width="3" height="3" fill="{PAPER}"/><path d="M0,1.5 H3" stroke="{INK}" stroke-width=".45"/></pattern>
  <radialGradient id="foxing" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="{PAPER}"/><stop offset="1" stop-color="#d9d0bb"/></radialGradient>
  <clipPath id="win"><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}"/></clipPath>
</defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#foxing)"/>
<g clip-path="url(#win)" fill="{INK}">
  {''.join(f'<path d="{d}"/>' for d in sky())}
  <circle cx="{MOON[0]}" cy="{MOON[1]}" r="{MOON[2]}" fill="none" stroke="{INK}" stroke-width=".5"/>
  {gulls()}
  {''.join(sea())}
  <g transform="translate(380,146) scale(.86)" stroke="{INK}" stroke-linejoin="round">
    <g class="ship-wrap">{SHIP.replace('class="hull"', 'class="hull" fill="url(#cross)" stroke-width="1"').replace('<g class="sail">', '<g class="sail" fill="url(#fine)" stroke-width=".8">').replace('class="flag"', f'class="flag" fill="{INK}"')}</g>
  </g>
</g>
<rect x="{X0 - 6}" y="{Y0 - 6}" width="{X1 - X0 + 12}" height="{Y1 - Y0 + 12}" fill="none" stroke="{INK}" stroke-width="1.4"/>
<rect x="{X0 - 2}" y="{Y0 - 2}" width="{X1 - X0 + 4}" height="{Y1 - Y0 + 4}" fill="none" stroke="{INK}" stroke-width=".4"/>
<text x="{W / 2}" y="{H - 18}" text-anchor="middle" font-family="'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif" font-size="13" letter-spacing="6" fill="{INK}">CAHTEH</text>
</svg>
"""
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "plate.svg")
open(out, "w").write(svg)
print(len(svg) // 1024, "KB")
