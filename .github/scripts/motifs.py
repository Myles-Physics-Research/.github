"""Deterministic chapter vignettes. The caller supplies the palette and a 300×96 box."""

from hashlib import sha256
from math import cos, pi, sin, sqrt


def _n(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def _pt(x, y):
    return f"{_n(x)} {_n(y)}"


def _line(d, c="b", alpha=.8, width=1.65, dash=""):
    pattern = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path class="{c}" d="{d}" stroke="currentColor" '
            f'opacity="{_n(alpha)}" stroke-width="{_n(width)}"{pattern}/>')


def _fill(d, c, alpha):
    return f'<path d="{d}" class="{c}" fill="currentColor" opacity="{_n(alpha)}"/>'


def _rim(x, y, r, c, alpha=1, width=1.5):
    return (f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" class="{c}" '
            f'stroke="currentColor" opacity="{_n(alpha)}" stroke-width="{_n(width)}"/>')


def _flare(x, y, c, size):
    glow = "gold" if c == "a" else "blue"
    return (f'<g transform="translate({_pt(x, y)}) scale({_n(size)})">'
            f'<circle r="18" fill="url(#{glow})"/>'
            + _fill("M-10 0Q-1 -1 0 -12Q1 -1 10 0Q1 1 0 12Q-1 1 -10 0Z", c, .95)
            + '<circle class="core" fill="currentColor" r="2.35"/></g>')


def _attention(t):
    # Nested arcs tie a query to a few earlier positions in the sequence.
    k = 9 + t
    x = 39 + 19*k
    yield _line("M6 48C20 48 24 59 39 59H280", "c", .42)
    for i in range(k):
        u = 39 + i*19
        top = 56 - (k-i) * 56 / k
        active = i in (2, k-2)
        yield _line(f"M{u} 52C{u} {_n(top)} {x} {_n(top)} {x} 52",
                    "a" if active else "b", .97 if active else .4 + .12*(i % 3),
                    2.6 if active else 1.5)
    for i in (1, 5, k):
        u = 39 + i*19
        y = 89 - 2*i
        yield _line(f"M{u} 66C{u} {y} 267 {y} 267 66", "b", .74, 1.8)
    for i in range(13):
        u = 39 + i*19
        active = i in (k, 2, k-2)
        c = "a" if active else "b"
        tile = f"M{u-5} 54h10v10h-10Z"
        yield _fill(tile, c, .83 if active else .27)
        yield _line(tile, c, .95 if active else .62, 1.45)
    yield _flare(x, 54, "a", 1.29)


def _arm(t):
    # Dotted target path and ghost links lead the eye to the end effector.
    yield _line("M6 48C40 48 48 58 72 58", "b", .76)
    yield _line("M30 81H128M62 81L71 65M101 81L91 65", "c", .79, 2.2)
    yield _fill("M62 81L73 64H91L101 81Z", "b", .22)
    yield _line("M82 58L145 49L195 15L221 26M82 58L109 13L174 39L190 61",
                "c", .32, 1.55)
    yield _line(f"M164 {76+t*4}C195 6 260 7 292 {60+t*3}", "a", .85, 2, "3 6")
    for link in ("M85 47L130 15L138 29L93 59Z", "M149 15L217 25L216 36L147 29Z"):
        yield _fill(link, "b", .3)
        yield _line(link, "b", .98, 2.35)
    for x, y, r in ((82, 58, 11), (139, 21, 10), (222, 31, 7)):
        yield _rim(x, y, r, "b", 1, 2.85)
        yield _rim(x, y, r*.39, "c", .88, 2.2)
    yield _line("M225 38L230 48M230 48L216 56L218 67L225 68M230 48L245 50L249 59L244 64",
                "a", 1, 3.65)
    yield _line("M199 81H286", "c", .65)
    yield _fill("M226 66H243V81H226Z", "a", .72)
    yield _flare(234, 73, "a", 1.12)


def _saddle(t):
    # Both families on the projected graph of u²-v² are exact quadratics.
    def at(u, v):
        return 154 + 81*u + 45*v, 46 - 7*u + 8*v + (29+t)*(u*u - v*v)

    def curve(k, across):
        p, q, r = (at(s, k) if across else at(k, s) for s in (-1, 0, 1))
        control = [2*b - (a+c)/2 for a, b, c in zip(p, q, r)]
        return f"M{_pt(*p)}Q{_pt(*control)} {_pt(*r)}"

    yield _line("M6 48Q14 48 28 45", "c", .73)
    for side in (True, False):
        for i in range(-6, 7):
            edge = abs(i) == 6
            c = "a" if i > 0 else "b"
            yield _line(curve(i/6, side), c, 1 if edge else .35 + .04*abs(i),
                        2.2 if edge else 1.4)
    yield _line("M28 45L280 47", "c", .66, 1.4, "3 5")
    yield _flare(*at(.65, 1), "a", .96)
    yield _flare(*at(-.58, -1), "b", .84)


def _mobius(t):
    # Follow the same continuous edge through a half twist and back again.
    def at(theta, v):
        twist = theta/2 + .43 + .15*t
        r = 95 + 27*v*cos(twist)
        return 152 + r*cos(theta), 48 + .24*r*sin(theta) + 17*v*sin(twist) - 6*cos(theta)

    def strand(v, lo, hi):
        step = pi/5
        samples = [at(j*step, v) for j in range(lo-1, hi+2)]
        d = "M" + _pt(*samples[1])
        for p, q, r, s in zip(samples, samples[1:], samples[2:], samples[3:]):
            first = [b + (c-a)/6 for a, b, c in zip(p, q, r)]
            last = [c - (e-b)/6 for b, c, e in zip(q, r, s)]
            d += f"C{_pt(*first)} {_pt(*last)} {_pt(*r)}"
        return d

    yield _line("M6 48Q35 48 57 54", "c", .72)
    for i in range(-3, 4):
        yield _line(strand(i/3, 0, 10), "a" if i > 0 else "b",
                    1 if abs(i) == 3 else .5, 2.6 if abs(i) == 3 else 1.55)
    for j in range(20):
        a, b = at(j*pi/10, -1), at(j*pi/10, 1)
        yield _line(f"M{_pt(*a)}L{_pt(*b)}", "b" if j < 10 else "a", .38, 1.4)
    yield _flare(*at(.18, 1), "a", .98)


def _interference(t):
    # Two wave packets open around the same axis and merge into a single beam.
    yield _line("M6 48H36", "b", .88, 2.2)
    for sign, c in ((-1, "b"), (1, "a")):
        x, y = 123 + 16*sign + 3*t, 46 + 29*sign
        for offset in (-8, 0, 8):
            u = y + offset
            path = f"M36 48C70 48 {x-39} {u} {x} {u}S174 48 210 48"
            yield _line(path, c, .88 if offset == 0 else .4, 2 if offset == 0 else 1.35)
        path = (f"M36 48C{(36+x)//2} 48 {x-45} {y+6*sign} {x-30} {y+6*sign}"
                f"s18 {-15*sign} 30 {-15*sign}s17 {17*sign} 30 {17*sign}S179 48 210 48")
        yield _line(path, c, 1, 2.45)
        yield _line(path, c, .12, 7)
    yield _line("M210 48H292", "a", .77, 2)
    yield _line("M210 48C232 48 231 13 247 48S266 48 288 48", "a", .99, 2.95)
    yield _flare(36, 48, "b", .96)
    yield _flare(210, 48, "a", 1.48)


def _precession(t):
    # Project elliptical orbits after advancing the apsidal axis about one focus.
    a, e = 101, .74 + t*.02
    b = a * sqrt(1-e*e)
    yield _line("M6 48H97", "c", .72)
    length = a * (1+e)

    def apoapsis(angle):
        return 97 + length*cos(angle), 48 + length*sin(angle)*.36

    start, end = _pt(*apoapsis(-.44)), _pt(*apoapsis(.4))
    sector = f"M97 48L{start}A{_pt(length, length*.36)} 0 0 1 {end}Z"
    yield _fill(sector, "b", .09)
    yield _line(f"M{start}L97 48L{end}", "c", .58, 1.4, "4 6")
    for i in range(5):
        angle = -.44 + .21*i
        transform = f"rotate({_n(angle*180/pi)})"
        c = "a" if i == 4 else "b"
        yield (f'<ellipse transform="translate(97 48) scale(1 .36) {transform}" '
               f'cx="{_n(a*e)}" cy="0" rx="{a}" ry="{_n(b)}" '
               f'class="{c}" stroke="currentColor" opacity="{_n(.48+.13*i)}" '
               f'stroke-width="{4.7 if i == 4 else 3.3}"/>')
        if i < 4:
            yield _rim(*apoapsis(angle), 2.55, "b", .97, 1.8)
    yield _rim(97, 48, 10, "b", .69)
    yield _flare(97, 48, "b", 1.13)
    yield _flare(*apoapsis(.4), "a", 1.12)


_STUDIES = {"AI": (_attention, _arm), "Math": (_saddle, _mobius),
            "Physics": (_interference, _precession)}


def draw(field, key, variant=None):
    """Render a fixed approved plate (0/1) or a bounded, stable study for a new key."""
    choices = _STUDIES[field]
    if variant is None:
        seed = sha256(key.encode("utf-8")).digest()
        variant, t = seed[0] % 2, seed[1] % 3 - 1
    elif type(variant) is int and variant in (0, 1):
        t = 0
    else:
        raise ValueError("Expected variant 0, 1 or None")
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(choices[variant](t)) + "</g>")
