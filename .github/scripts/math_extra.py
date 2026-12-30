"""Small independent vignettes for six mathematics topics. All coordinates are local."""
from math import cos, hypot, pi, sin, sqrt

from motifs import _line, _pt, _flare, _fill, _rim, _n


def _lattice():
    # Two monotone paths between opposite corners of an eight-by-four grid.
    yield _line("M6 48C24 48 17 84 40 84", "c", .78, 1.8)
    grid = "".join(f"M{x} 12V84" for x in range(40, 281, 30))
    grid += "".join(f"M40 {y}H280" for y in range(12, 85, 18))
    yield _line(grid, "c", .43, 1.5)
    upper = [(40, 84), (40, 66), (70, 66), (70, 48), (130, 48),
             (130, 30), (190, 30), (190, 12), (280, 12)]
    lower = [(40, 84), (130, 84), (130, 66), (190, 66), (190, 48),
             (250, 48), (250, 30), (280, 30), (280, 12)]

    def join(path):
        return "L".join(_pt(*p) for p in path)

    yield _fill("M" + join(upper + lower[::-1]) + "Z", "b", .1)
    yield _line("M40 84L280 12", "c", .7, 1.5, "3 6")
    for path, ink in ((upper, "b"), (lower, "a")):
        yield _line("M" + join(path), ink, 1, 2.6)
        for x, y in path[1:-1]:
            yield _rim(x, y, 1.8, ink, .98, 2.7)
    yield _flare(40, 84, "b", .94)
    yield _flare(280, 12, "a", 1)


def _descent():
    # Gradient descent on a rotated quadratic. A long step overshoots
    # across the narrow axis while shrinking both coordinates.
    theta, major, minor = -.16, 114, 33
    c, s = cos(theta), sin(theta)

    def point(u, v):
        return (166 + c*u - s*v, 47 + s*u + c*v)

    u, v = -105, -38
    path = [point(u, v)]
    for i in range(10):
        u *= 1 - 1.7*(minor/major)**2
        v *= -.7
        path.append(point(u, v))
    yield _line(f"M6 48Q26 48 {_pt(*path[0])}", "c", .7)
    for index in range(1, 6):
        r = index/5
        yield (f'<ellipse transform="matrix({_pt(c, s)} {_pt(-s, c)} 166 47)" '
               f'rx="{_n(major*r)}" ry="{_n(minor*r)}" class="b" stroke="currentColor" '
               f'opacity="{_n(.54+.4*r)}" stroke-width="1.85"/>')
    yield _line("M" + "L".join(_pt(*p) for p in path), "a", 1, 2.65)
    yield _line(f"M{_pt(*path[-1])}L166 47", "a", .77, 1.7, "2 4")
    for x, y in path[:6]:
        yield _rim(x, y, 2.25, "a", 1, 2.75)
    yield _flare(166, 47, "a", 1.17)


def _field():
    # The highlighted solution g satisfies y' = g'(x) + (g(x)-y)/32.
    def tangent(x):
        angle = pi*(x-6)/138
        return 48 + 30*sin(angle), (30*pi/138)*cos(angle)

    curve = "M6 48"
    for x in range(6, 282, 23):
        p, u = tangent(x)
        q, v = tangent(x+23)
        curve += (f"C{_pt(x+23/3, p+23*u/3)} {_pt(x+46/3, q-23*v/3)} "
                  f"{_pt(x+23, q)}")
    yield _line(curve, "c", .35, 4)
    arrows = []
    for x in range(32, 289, 28):
        g, slope = tangent(x)
        for y in range(14, 85, 17):
            m = slope + (g-y)/32
            u = 1/hypot(1, m)
            v = u*m
            arrows.append(f"M{_pt(x-8*u, y-8*v)}L{_pt(x+8*u, y+8*v)}"
                          f"L{_pt(x+3*u+3*v, y+3*v-3*u)}")
    yield _line("".join(arrows), "b", .8, 1.7)
    yield _line(curve, "a", 1, 2.85)
    yield _flare(144, 48, "a", 1.06)


def _lorenz():
    # The x,z projection of one Lorenz trajectory. Integrate with classical
    # RK4 and use endpoint velocities for a smooth, compact cubic path.
    def velocity(p):
        x, y, z = p
        return 10*(y-x), x*(28-z)-y, x*y-8*z/3

    def step(p, v, dt):
        return tuple(a+dt*b for a, b in zip(p, v))

    def advance(p):
        a = velocity(p)
        b = velocity(step(p, a, .005))
        c = velocity(step(p, b, .005))
        d = velocity(step(p, c, .01))
        return tuple(t + (i+2*j+2*k+l)/600 for t, i, j, k, l in zip(p, a, b, c, d))

    def screen(p):
        return 153+7.4*p[0], 103-2.18*p[2]

    p = (-17, -20, 27)
    yield _line(f"M6 48Q16 48 {_pt(*screen(p))}", "c", .8)
    wing = p[0] > 0
    d = "M" + _pt(*screen(p))
    highlight = p
    for _ in range(174):
        a = screen(step(p, velocity(p), .05/3))
        for _ in range(5):
            p = advance(p)
        b = screen(step(p, velocity(p), -.05/3))
        d += f"C{_pt(*a)} {_pt(*b)} {_pt(*screen(p))}"
        if p[0] > highlight[0]:
            highlight = p
        if (p[0] > 0) != wing:
            yield _line(d, "a" if wing else "b", .72, 1.65)
            d = "M" + _pt(*screen(p))
            wing = not wing
    yield _line(d, "a" if wing else "b", .83, 1.8)
    yield _flare(*screen(highlight), "a", 1.1)


def _trend():
    # Ordinary least squares with a two-standard-error band for the mean.
    ys = (80, 57, 71, 84, 54, 66, 39, 64, 45, 25, 52, 35, 44, 13, 27, 9, 31)
    points = [(32+16*i, y) for i, y in enumerate(ys)]
    mean = sum(ys)/len(ys)
    xx = sum((x-160)**2 for x, _ in points)
    slope = sum((x-160)*(y-mean) for x, y in points)/xx

    def line(x):
        return mean + slope*(x-160)

    error = sqrt(sum((y-line(x))**2 for x, y in points)/(len(ys)-2))

    def edge(x, side):
        se = error*sqrt(1/len(ys)+(x-160)**2/xx)
        return _pt(x, line(x) + 2*side*se)

    yield _line(f"M6 48Q18 48 32 {_n(line(32))}", "c", .75)
    band = [edge(x, -1) for x, _ in points] + [edge(x, 1) for x, _ in reversed(points)]
    yield _fill("M" + "L".join(band) + "Z", "b", .16)
    for x, y in points:
        yield _line(f"M{_pt(x, y)}V{_n(line(x))}", "c", .59, 1.45)
        yield _rim(x, y, 2.6, "b", .98, 3.4)
    yield _line(f"M32 {_n(line(32))}L288 {_n(line(288))}", "a", 1, 2.65)
    yield _flare(160, mean, "a", 1.12)


def _newton():
    # Newton's method for a reciprocal. Each tangent intersects the axis
    # below the next point on the blue curve.
    def value(x):
        return 91 - 3444/(x+12)

    def slope(x):
        return 3444/(x+12)**2

    axis = 76
    yield _line("M6 48Q19 48 30 76H291", "c", .8, 1.7)
    curve = "M30 9"
    for x in range(30, 286, 32):
        curve += (f"C{_pt(x+32/3, value(x)+32*slope(x)/3)} "
                  f"{_pt(x+64/3, value(x+32)-32*slope(x+32)/3)} {_pt(x+32, value(x+32))}")
    yield _line(curve, "b", .98, 2.7)
    x = 30
    for _ in range(4):
        y = value(x)
        next_x = x + (axis-y)/slope(x)
        yield _line(f"M{_pt(x, y)}V76", "c", .72, 1.75, "3 4")
        yield _line(f"M{_pt(x, y)}L{_pt(next_x, axis)}", "a", 1, 2.35)
        yield _rim(x, y, 2.05, "b", .98, 2.65)
        yield _rim(x, axis, 2, "a", .99, 2.45)
        x = next_x
    yield _flare(3444/15-12, axis, "a", 1.14)


def draw(variant):
    plates = (_lattice, _descent, _field, _lorenz, _trend, _newton)
    if type(variant) is not int or not 0 <= variant < len(plates):
        raise ValueError("Expected a mathematical plate index from 0 to 5")
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(plates[variant]()) + "</g>")
