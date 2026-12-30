"""Static physics studies for a 300 by 96 chapter plate."""

from math import exp, pi, sin

from motifs import _line, _pt, _flare, _fill, _rim, _n


def _magnetosphere():
    # The solar wind compresses the sunward field and stretches the night side.
    yield _line("M6 48H47M15 30H37M25 65H39M41 19H53M12 75H31", "a", .86, 2.2)
    yield _line("M33 43L42 48L33 53", "a", .94, 2.5)
    yield _line("M122 5C30 9 30 87 122 91", "a", .93, 2.9)
    yield _line("M88 4C52 12 38 30 38 40M42 63Q52 81 83 91", "a", .51)
    shell = "M292 15C171 9 66 -2 66 48S171 87 292 81"
    yield _fill(shell + "Z", "b", .06)
    yield _line(shell, "b", .98, 2.8)
    for side in (1, -1):
        yield f'<g transform="translate(0 48) scale(1 {side})">'
        yield _line("M116 -15C107 -40 77 -27 77 0M110 -11C95 -22 91 -11 91 0",
                    "b", .89, 2.15)
        yield _line("M122 -16C122 -36 166 -38 283 -26", "b", .78, 1.95)
        yield _line("M128 -15C150 -44 225 -11 291 -15", "a", .98, 2.6)
        yield _line("M132 -12C162 -33 203 -8 239 0Q267 7 291 7", "b", .86, 2.25)
        yield _line("M136 -8C156 -20 176 -9 176 0", "b", .74, 1.8)
        yield "</g>"
    yield _fill("M122 32A16 16 0 1 1 122 64A9 16 0 0 1 122 32Z", "b", .24)
    yield _fill("M122 32A16 16 0 1 0 122 64A9 16 0 0 1 122 32Z", "a", .78)
    yield _rim(122, 48, 16, "b", 1, 2.6)
    yield _line("M122 32A16 16 0 0 0 122 64", "a", 1, 2.9)
    yield _flare(53, 48, "a", .95)
    yield _flare(239, 48, "b", 1.19)


def _receiver():
    # A distant dish sits in silhouette beyond the main reflector.
    yield _line("M6 48C32 48 24 86 53 86H147C195 86 210 72 248 79Q267 83 291 80",
                "c", .62, 1.9)
    yield _fill("M237 58Q242 76 270 74ZM242 79L248 68L257 80Z", "c", .71)
    yield _line("M237 58L270 74M244 61L256 57L263 70", "c", .75, 2.15)
    yield _fill("M61 86L78 59H88L105 86Z", "b", .22)
    yield _line("M51 86H115M61 86L78 59H88L105 86M69 74H97", "b", .99, 3.5)
    yield _rim(83, 59, 5, "b", 1, 3.2)
    # With aperture 102 and depth 19.125 the focus is 34 above the vertex.
    yield '<g transform="translate(83 56) scale(1.55 .9) rotate(45)">'
    bowl = "M-51 -19.125Q0 19.125 51 -19.125"
    yield _fill(bowl + "Q0 -8 -51 -19.125Z", "b", .32)
    yield _line(bowl + "Q0 -30 -51 -19.125Z", "b", 1, 3.45)
    yield _line("M-51 -19.125Q0 -8 51 -19.125", "b", .84, 2.15)
    yield _line("M-34 -19L0 -34L34 -19M0 -34V-14", "a", 1, 2.65)
    yield "</g>"
    yield _line("M282 9L120 34L283 43", "a", .48, 1.5, "5 6")
    yield _line("M149 16Q146 38 171 48", "a", .99, 3.5)
    yield _line("M181 10Q175 41 213 50", "a", .86, 3.05)
    yield _line("M221 7Q217 41 267 48", "a", .72, 2.7)
    yield _flare(120.26, 34.36, "a", 1.62)


def _phonon():
    # A transverse acoustic mode. Each column moves in phase across the lattice.
    sites = [(34 + i*15, 48 - 16*sin(i*pi/4)) for i in range(17)]
    yield _line("M6 48C18 48 25 56 34 48", "a", .96, 2.6)
    yield _line("M230 12H285L277 6M285 12L277 18", "a", .91, 2.4)
    for x, y in sites:
        yield _line(f"M{_pt(x, y-20)}v40", "b", .5, 1.7)
    for dy in (-20, 20):
        yield _line("M" + "L".join(_pt(x, y+dy) for x, y in sites), "b", .79, 2)
        for x, y in sites:
            yield _rim(x, y+dy, 2.55, "b", .95, 2.9)
    wave = "M34 48"
    for sign in (-1, 1, -1, 1):
        wave += f"c11 {9*sign} 17 {16*sign} 30 {16*sign}s19 {-7*sign} 30 {-16*sign}"
    yield _line(wave, "a", 1, 3.5)
    for x, y in sites:
        yield _rim(x, y, 2.5, "a", 1, 3.8)
    for i in (2, 14):
        yield _flare(*sites[i], "a", 1.08)


def _wake():
    # A staggered vortex street. The two rows wind in opposite directions.
    yield _line("M6 48H32M10 31Q25 31 40 17M10 65Q25 65 40 79", "c", .75, 2)
    yield _rim(53, 48, 15, "b", 1, 3.4)
    yield _fill("M53 33a15 15 0 0 0 0 30a9 15 0 0 1 0 -30Z", "b", .62)
    yield _line("M24 41C47 16 66 16 104 11", "b", .97, 3.1)
    yield _line("M24 55C60 92 79 65 124 80Q141 85 153 85", "a", .97, 3.1)
    yield _line("M79 48Q92 61 104 61C123 61 134 35 153 35S183 61 202 61"
                "S232 35 251 35Q268 35 289 51", "c", .6, 2.1)
    yield _line("M130 16C147 35 174 11 202 11M229 16C250 30 264 10 291 11",
                "b", .84, 2.6)
    yield _line("M179 80C201 62 220 84 251 85M276 81L291 74", "a", .84, 2.6)
    for i in range(4):
        x, y = 104 + 49*i, 32 if i % 2 == 0 else 64
        c = "b" if i % 2 == 0 else "a"
        yield f'<g transform="translate({_pt(x, y)}) scale(1 {(-1)**i})">'
        yield _line("M0 -21C31 -21 30 20 0 20C-24 20 -24 -11 -4 -11"
                    "C12 -11 13 8 1 8C-6 8 -6 0 -2 0", c, .99, 3.2)
        yield _flare(0, 0, c, .93 if i in (0, 3) else .56)
        yield "</g>"


def _speeds():
    # Maxwell speed distributions at three temperatures. Peak height varies
    # inversely with the most probable speed so the total area stays fixed.
    yield _line("M6 48C30 48 10 84 36 84H291", "c", .75, 2)
    for mode, c, opacity in ((120, "a", 1), (65, "c", .82), (38, "b", 1)):
        peak = 68*38/mode
        d = "M36 84"
        last, y0, slope0 = 0, 84, 0
        for i in range(1, 14):
            v = min(i*mode/4, 256)
            r = v/mode
            scale = peak*exp(1-r*r)
            y = 84 - scale*r*r
            slope = -2*r*(1-r*r)*scale/mode
            h = (v-last)/3
            d += (f"C{_pt(36+last+h, y0+h*slope0)} "
                  f"{_pt(36+v-h, y-h*slope)} {_pt(36+v, y)}")
            last, y0, slope0 = v, y, slope
            if v == 256:
                break
        yield _fill(d + "V84Z", c, .12)
        yield _line(f"M{_pt(36+mode, 84-peak)}V84", c, .56, 1.6, "2 5")
        yield _line(d, c, opacity, 3.05)
        if c != "c":
            yield _flare(36+mode, 84-peak, c, .82 if c == "b" else 1.15)


_STUDIES = (_magnetosphere, _receiver, _phonon, _wake, _speeds)


def draw(variant):
    if type(variant) is not int or not 0 <= variant < len(_STUDIES):
        raise ValueError("Expected an integer variant from 0 to 4")
    study = _STUDIES[variant]
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(study()) + "</g>")
