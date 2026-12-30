"""Seven physics chapter studies for the shared 300 × 96 SVG canvas."""

from motifs import _fill, _flare, _line, _n, _pt, _rim


def _well():
    # The first three standing waves in a box, offset by their energy levels.
    yield _line("M6 48C30 48 20 11 41 11H54V87H246V11H289", "c", .94, 3.1)
    for i in range(5):
        y = 21 + 14*i
        yield _line(f"M42 {y+8}l12 -8M246 {y+8}l12 -8", "b", .5, 1.8)
    for n, y, amp in ((1, 76, 9), (2, 55, 9), (3, 20, 11)):
        yield _line(f"M54 {y}H246", "c", .56, 1.55, "4 5")
        width = 192//n
        for i in range(n):
            x = 54 + i*width
            h = amp*(-1)**(i+1)
            c = "b" if n < 3 else "a"
            d = (f"M{x} {y}c{_pt(.18*width, .6*h)} {_pt(.33*width, h)} {width//2} {h}"
                 f"s{_pt(.32*width, -.4*h)} {width//2} {-h}")
            yield _fill(d + "Z", c, .19 if h < 0 else .09)
            yield _line(d, c, 1, 3.1)
    yield _flare(150, 67, "b", .8)
    yield _flare(182, 19, "a", .85)


def _splitter():
    # A diagonal optical interface in a cube splits an incident beam at right angles.
    yield _line("M6 48C34 48 30 61 48 61H142", "b", .97, 2.5)
    yield _fill("M109 40L126 28H190L173 40Z", "b", .19)
    yield _fill("M173 40L190 28V78L173 90Z", "c", .13)
    yield _line("M109 40L126 28H190L173 40M190 28V78L173 90", "c", .79, 1.8)
    yield _line("M109 40H173V90H109Z", "b", .93, 2.45)
    yield _fill("M113 90L163 40L180 28L130 78Z", "b", .29)
    yield _line("M113 90L163 40M130 78L180 28", "b", 1, 2.7)
    for x in (53, 68, 83, 98):
        yield _line(f"M{x-4} 47Q{x+3} 61 {x-4} 75", "b", .86, 2.6)
    yield _line("M40 61H142", "b", .18, 11)
    yield _line("M142 61V6M135 14L142 6L149 14", "b", 1, 3)
    yield _line("M142 61V6", "b", .17, 9)
    yield _line("M142 61H284M275 54L284 61L275 68", "a", 1, 3)
    yield _line("M142 61H279", "a", .16, 9)
    for x in (210, 230, 250):
        yield _line(f"M{x-4} 50Q{x+3} 61 {x-4} 72", "a", .96, 2.6)
    yield _flare(142, 61, "a", 1.36)


def _tracks():
    # Bubble chamber. Curvature grows as the charged tracks lose momentum.
    yield _line("M6 48H116", "b", .97, 2.55)
    yield _line("M48 34Q94 30 116 48T208 78L289 88", "c", .66, 1.65, "2 5")
    yield _line("M116 48Q86 24 71 49C48 83 99 96 97 67C96 47 69 60 80 72",
                "b", .89, 2.6)
    yield _line("M116 48C132 26 96 3 83 19C70 38 105 42 100 25", "c", .72, 2.1)
    yield _line("M116 48C165 -2 211 4 254 19L292 36", "b", 1, 3.2)
    yield _line("M116 48C161 36 204 41 240 66L275 89", "a", .85, 2.5)
    yield _line("M116 48C141 97 185 99 199 72C212 41 162 41 164 66"
                "C166 86 190 73 182 63", "a", 1, 3.25)
    yield _line("M212 10C248 8 255 58 223 52C203 49 207 27 222 28"
                "C234 29 229 44 222 40", "b", .94, 2.55)
    yield _line("M212 10Q253 1 290 14M116 48Q115 76 139 91", "c", .71, 1.95)
    yield _flare(116, 48, "a", 1.4)
    yield _flare(212, 10, "b", .53)

def _nucleon(x, y, size, c):
    yield f'<g class="{c}" transform="translate({_pt(x, y)}) scale({_n(size)})">'
    yield '<circle r="10" fill="currentColor" opacity=".36"/>'
    yield _rim(0, 0, 10, c, .98, 1.85)
    yield _fill("M-9 2Q-8 -9 4 -8Q-1 -3 -9 2", c, .93)
    yield _fill("M-8 4Q2 6 8 -5A9 9 0 0 1 -8 4Z", c, .47)
    yield '</g>'


def _nuclei():
    # A departing alpha particle. Shared highlights tie the two groups together.
    yield _line("M6 48H64", "b", .74, 2.1)
    yield _line("M79 9C18 29 40 90 102 90M138 11Q168 34 153 64", "b", .63, 1.9)
    yield _line("M35 36C39 22 48 14 59 9M157 73L150 82", "b", .54, 1.85)
    for x, y, radius, c in ((73, 29, 1, "b"), (92, 19, 1, "a"), (113, 19, 1.05, "b"),
                            (131, 34, 1.03, "b"), (134, 56, 1, "a"), (118, 72, 1.03, "b"),
                            (95, 77, 1, "b"), (75, 68, .95, "a"), (66, 49, 1.05, "a"),
                            (92, 41, 1.2, "b"), (114, 42, 1.13, "a"), (104, 60, 1.17, "b")):
        yield from _nucleon(x, y, radius, c)
    yield _line("M145 42L225 26M145 54L225 38", "b", .63, 1.8)
    yield _line("M146 48L227 32", "a", .98, 2.7, "10 6")
    yield _line("M159 74Q207 56 224 51", "c", .53, 1.6)
    for x, y, c in ((237, 23, "b"), (257, 18, "a"), (242, 43, "a"), (262, 38, "b")):
        yield from _nucleon(x, y, .98, c)
    yield _line("M272 7Q292 21 283 42M278 52L273 57", "a", .86, 2.4)


def _expansion():
    # Comoving cross-sections grow apart along an expanding spatial slice.
    yield _line("M6 48H35", "b", .75, 2)
    top = "M36 42C47 21 57 31 113 28S204 23 269 7"
    bottom = "M36 54C47 75 57 65 113 68S204 73 269 89"
    yield _fill(top + "V89C204 73 173 71 113 68S47 75 36 54Z", "b", .08)
    for d in (top, bottom):
        yield _line(d, "b", .93, 2.45)
    for x, r in ((45, 14), (56, 17), (73, 18), (103, 19.6), (145, 22.3),
                 (202, 28.2), (269, 41)):
        c = "a" if x == 269 else "b"
        yield (f'<ellipse cx="{x}" cy="48" rx="{_n(.41*r)}" ry="{r}" '
               f'class="{c}" stroke="currentColor" stroke-width="{2.8 if x == 269 else 1.8}" '
               f'opacity="{1 if x == 269 else .68}"/>')
    yield _line("M36 48H285M36 45C58 32 121 47 284 31M36 51C58 64 121 49 284 65",
                "b", .53, 1.5)
    for x, y, size in ((91, 45, .47), (169, 52, .76), (236, 33, 1)):
        yield f'<g transform="translate({x} {y}) rotate(-28) scale({_n(size)})">'
        for sign in (-1, 1):
            yield _line(f"M0 0c{-11*sign} {10*sign} {-23*sign} {-13*sign} 0 {-10*sign}"
                        f"q{13*sign} {2*sign} {17*sign} {10*sign}", "a", 1, 2.65)
        yield _flare(0, 0, "a", .8)
        yield "</g>"
    yield _flare(36, 48, "b", .91)

def _prominence():
    # Coronal loops on a curved solar limb. Leave a dark channel between the feet.
    yield _line("M6 48Q21 48 25 64T47 79", "b", .83, 2)
    yield _line("M16 90Q149 41 291 89", "a", .97, 3.55)
    yield _line("M42 88Q152 54 267 89", "a", .67, 2.05)
    yield _line("M76 88Q158 68 224 87", "a", .4, 1.6)
    loop = "M88 70C83 34 91 27 130 17C197 -2 234 6 210 70"
    yield _fill(loop + "C218 32 194 22 150 28S91 45 88 70", "a", .19)
    yield _line(loop, "a", 1, 3.6)
    yield _line("M84 70C69 48 92 15 137 24S221 6 214 67", "a", .78, 2.15)
    yield _line("M92 70C109 31 132 40 170 28S207 51 204 68", "a", .91, 2.3)
    yield _line("M88 70C111 8 155 68 187 32S235 6 265 12", "b", .95, 2.65)
    yield _line("M88 70C115 21 138 61 182 44S219 13 255 20", "b", .63, 1.85)
    yield _line("M70 71C63 28 28 43 41 54S89 64 82 27", "b", .82, 2.15)
    yield _line("M208 70C217 34 273 16 269 42C266 62 225 52 252 38"
                "M216 70Q236 46 287 66", "a", .85, 2.1)
    yield _line("M102 68Q125 44 174 66M114 67Q138 54 162 66M196 66Q185 47 153 53",
                "a", .81, 1.9)
    yield _flare(88, 70, "a", 1.32)
    yield _flare(210, 70, "a", 1.16)


def _chirp():
    # A tight binary, rising strain and frequency, then the damped ringdown.
    yield _line("M6 48H23M94 48H292", "c", .67, 1.7)
    for sign, c in ((-1, "b"), (1, "a")):
        yield f'<g transform="translate(59 48) rotate(-25) scale({sign})">'
        yield _line("M-27 -29C-59 8 -9 49 23 20C48 -3 19 -31 -2 -18"
                    "C-18 -8 -9 6 9 4", c, .94, 2.6)
        yield _flare(11, 4, c, 1)
        yield "</g>"
    x = 94
    widths = (31, 26, 22, 18, 15, 12, 10, 9, 8, 8, 8, 8, 8, 8, 8)
    heights = (4, 6, 8, 11, 15, 20, 26, 32, 39, 31, 21, 13, 7, 4, 2)
    for i, (width, amplitude) in enumerate(zip(widths, heights)):
        h = (-1)**i * amplitude * 4/3
        d = f"M{x} 48c{_pt(width*.2, h)} {_pt(width*.8, h)} {width} 0"
        c = "b" if i < 8 else "a"
        yield _line(d, c, 1, 2.55)
        yield _fill(d + "Z", c, .16)
        x += width


_STUDIES = (_well, _splitter, _tracks, _nuclei, _expansion, _prominence, _chirp)


def draw(variant):
    """Return a static fragment in the shared palette."""
    if type(variant) is not int or not 0 <= variant < len(_STUDIES):
        raise ValueError("Expected an integer variant from 0 to 6")
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(_STUDIES[variant]()) + "</g>")
