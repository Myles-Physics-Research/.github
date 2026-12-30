"""Static mathematical plates in the shared 300 by 96 chapter frame."""
from math import comb, cos, exp, pi, sin

from motifs import _line, _pt, _flare, _fill, _rim, _n


def _polygons():
    # Three successive Fibonacci pairs. The second number gives the chord step.
    tail = 6
    for x, radius, n, step in ((49, 25, 3, 1), (128, 32, 5, 2), (238, 40, 8, 3)):
        phase = 0 if n == 8 else pi
        dots = [(x + radius*cos(phase + i*2*pi/n), 48 + radius*sin(phase + i*2*pi/n))
                for i in range(n)]
        left, right = min(dots)[0], max(dots)[0]
        yield _line(f"M{_n(tail)} 48H{_n(left)}", "c", .68, 1.7)
        tail = right

        def loop(stride):
            return "M" + "L".join(_pt(*dots[i*stride % n]) for i in range(n)) + "Z"

        yield _fill(loop(1), "b", .08)
        if step > 1:
            yield _line(loop(1), "b", .66, 1.75)
        ink = "a" if n == 8 else "b"
        yield _line(loop(step), ink, .97, 2.45 if n == 3 else 2.05)
        for u, v in dots:
            yield _rim(u, v, 2.4, ink, 1, 2.5)
        if n == 5:
            yield _flare(*dots[0], "b", .92)
        if n == 8:
            yield _flare(*dots[0], "a", 1.18)


def _fourier():
    # Vertical projections of the first three odd harmonics of a square wave.
    phase, amplitude = .39, 35
    x, y = 53, 48
    yield _line("M6 48H289", "c", .52, 1.5)
    for k in (1, 3, 5):
        radius = amplitude/k
        u = x + radius*cos(k*phase)
        v = y - radius*sin(k*phase)
        yield _rim(x, y, radius, "b", .95 if k == 1 else .75, 2 if k == 1 else 1.6)
        yield _line(f"M{_pt(x, y)}L{_pt(u, v)}", "a", .94, 2.1)
        yield _rim(x, y, 1.55, "a", .96, 2.1)
        x, y = u, v
    yield _line(f"M{_pt(x, y)}H122", "a", .97, 2.35)

    # Cubic Hermite segments retain the slope at every join.
    def wave(terms):
        count = 6 * max(terms)
        dt, dx = (3*pi - 2*phase)/count, 166/count
        for j in range(count + 1):
            t = phase + j*dt
            u = 122 + j*dx
            v = 48 - amplitude*sum(sin(k*t)/k for k in terms)
            dv = -amplitude*dt*sum(cos(k*t) for k in terms)
            if j == 0:
                d = "M" + _pt(u, v)
            else:
                d += f"C{control} {_pt(u-dx/3, v-dv/3)} {_pt(u, v)}"
            control = _pt(u+dx/3, v+dv/3)
        return d

    yield _line(wave((1,)), "b", .79, 2)
    yield _line(wave((1, 3)), "b", .43, 1.55)
    yield _line(wave((1, 3, 5)), "a", 1, 2.5)
    yield _flare(x, y, "a", 1)
    yield _flare(205, 83, "b", .72)


def _probability():
    # Six fair decisions produce seven bins. Trace one route to the central bin.
    yield _line("M6 48C25 48 26 13 63 13", "b", .82, 1.8)
    yield _line("M63 79H292", "c", .72, 1.55)
    for j in range(6):
        for i in range(j+1):
            yield _rim(63 + 9*(2*i-j), 13 + 11*j, 1.65, "b", .9, 2.6)
    route = [0, 1, 2, 1, 0, 1, 0]
    dots = [(63 + 9*v, 13 + 11*j) for j, v in enumerate(route)]
    yield _line("M" + "L".join(_pt(*p) for p in dots), "a", .96, 2.4)
    for u, v in dots:
        yield _rim(u, v, 1.85, "a", .99, 2.75)
    yield _flare(63, 13, "a", .78)
    for k in range(7):
        x, h = 129 + 23*k, comb(6, k)*3.25
        bar = f"M{x} 79v-{_n(h)}h18V79Z"
        yield _fill(bar, "b", .2 if k != 3 else .32)
        yield _line(bar, "b", .84, 1.9)

    # Gaussian envelope with the same mean and variance, scaled to the peak.
    def value(t):
        return 79 - 65*exp(-t*t/3)

    curve = "M" + _pt(126.5, value(-3.5))
    for i in range(-7, 7):
        t = i/2
        mid = 2*value(t+.25) - (value(t)+value(t+.5))/2
        curve += f"Q{_pt(207+23*(t+.25), mid)} {_pt(207+23*(t+.5), value(t+.5))}"
    yield _line(curve, "a", .99, 2.55)
    yield _flare(207, 14, "a", 1.02)


def _squares():
    # A 3-4-5 triangle and its three exterior squares. Nine blue dots plus
    # sixteen gold dots form a second square with five dots on each side.
    yield _line("M6 48H48", "c", .74)
    for d, ink in (("M48 36h24v24H48Z", "b"),
                   ("M72 60h32v32H72Z", "a"),
                   ("M72 36L96 4L128 28L104 60Z", "c")):
        yield _fill(d, ink, .15)
        yield _line(d, ink, .95, 2.35)
    yield _line("M72 36L104 60M72 52h8v8", "b", .98, 1.95)
    yield _line("M128 28C151 28 164 12 200 12M104 92C151 92 169 84 200 84",
                "c", .55, 1.6, "3 5")
    yield _flare(128, 28, "b", .92)
    yield _line("M200 12h72v72h-72Z", "b", .83, 1.9)
    yield _fill("M214.4 26.4H272V84H214.4Z", "a", .13)
    yield _line("M214.4 84V26.4H272", "a", .95, 2.05)
    for i in range(5):
        for j in range(5):
            yield _rim(207.2+i*14.4, 19.2+j*14.4, 2.1,
                       "b" if not i or not j else "a", .99, 3.1)


def _logic():
    # Reduced decision diagram for XOR. A dashed branch means false, a solid
    # one true. The two assignments with unequal bits reach the filled square.
    yield _line("M6 48H25", "c", .75)
    yield _line("M47 44C74 44 78 17 110 17M132 17H248", "b", .95, 2.45, "5 5")
    yield _line("M47 52C74 52 78 79 110 79M132 79C189 79 183 17 248 17",
                "a", .98, 2.55)
    yield _line("M132 79H248", "b", .95, 2.45, "5 5")
    yield _line("M132 17C189 17 183 79 248 79", "a", .98, 2.55)
    for x, y in ((36, 48), (121, 17), (121, 79)):
        yield _rim(x, y, 11, "b", .97, 2.65)
        yield _rim(x, y, 3.2, "b", .67, 2.35)
    yield _line("M248 6h22v22h-22Z", "b", .93, 2.6)
    yield _fill("M248 68h22v22h-22Z", "a", .83)
    yield _line("M248 68h22v22h-22Z", "a", 1, 2.35)
    yield _flare(259, 79, "a", .84)


def draw(variant):
    plates = (_polygons, _fourier, _probability, _squares, _logic)
    if type(variant) is not int or not 0 <= variant < len(plates):
        raise ValueError("Expected a mathematical plate index from 0 to 4")
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(plates[variant]()) + "</g>")
