"""Three nonliteral ornaments for uncategorized mathematics collections."""
from motifs import _line, _pt, _flare, _fill


def _facets():
    # One folded silhouette. Every seam is inked once.
    pts = ((30, 48), (83, 19), (129, 34), (183, 8), (226, 39), (284, 24),
           (241, 78), (185, 63), (124, 87), (75, 57), (157, 45))

    def seam(*indices):
        return "M" + "L".join(_pt(*pts[i]) for i in indices)

    yield _line("M6 48H30", "c", .7)
    for corners, ink, density in (
        ((0, 1, 9), "b", .13), ((1, 2, 9), "b", .32),
        ((2, 8, 9), "b", .07), ((2, 10, 8), "b", .26),
        ((2, 3, 10), "b", .1), ((3, 4, 10), "a", .27),
        ((8, 10, 7), "c", .12), ((10, 4, 7), "a", .08),
        ((7, 4, 6), "a", .32), ((4, 5, 6), "a", .1),
    ):
        yield _fill(seam(*corners) + "Z", ink, density)
    yield _line(seam(1, 9, 2, 8) + seam(8, 10, 3), "b", .87, 1.8)
    yield _line(seam(10, 7, 4, 6), "a", .86, 1.8)
    yield _line(seam(8, 9, 0, 1, 2, 3), "b", .98, 2.25)
    yield _line(seam(3, 4, 5, 6, 7, 8), "a", .97, 2.25)
    yield _line(seam(2, 10, 4), "c", .87, 2)
    yield _flare(*pts[10], "a", 1.02)


def _agate():
    # Offset layers of colour with a shared broad shoulder and a low, quiet cove.
    yield _line("M6 48H28", "c", .75)
    bands = (
        "M28 48C29 18 80 9 118 22C161 37 192 2 242 12C302 24 288 86 229 86"
        "C181 86 172 63 122 77C72 91 27 78 28 48Z",
        "M43 49C45 28 80 18 118 31C160 45 196 10 239 20C285 31 277 75 229 77"
        "C190 79 172 54 122 67C79 79 41 72 43 49Z",
        "M61 50C64 37 83 28 119 40C158 54 203 19 236 28C269 37 265 65 231 68"
        "C196 71 179 45 124 58C83 68 59 64 61 50Z",
        "M177 44C201 36 213 32 231 36C254 41 253 57 232 59C210 61 199 46 177 44Z",
    )
    for i, path in enumerate(bands):
        colour = "b" if i < 2 else "a"
        yield _fill(path, colour, .055 if i < 3 else .22)
        yield _line(path, colour, .98 if i in (0, 3) else .76, 2.4 if i == 0 else 1.95)
    yield _flare(94, 50, "b", .93)
    yield _flare(230, 47, "a", .82)


def _fan():
    # Vary the negative space between the ribs rather than scaling one path.
    yield _line("M6 48C52 48 72 79 132 79", "c", .72)
    ribs = (
        "M116 74Q51 67 34 26Q83 41 116 74Z",
        "M125 71Q81 42 84 10Q119 29 125 71Z",
        "M135 68Q118 26 151 7Q161 36 135 68Z",
        "M146 71Q165 22 215 13Q193 53 146 71Z",
        "M157 76Q209 32 274 39Q224 72 157 76Z",
        "M169 82Q232 66 284 72Q237 95 169 82Z",
    )
    for i, path in enumerate(ribs):
        ink = "b" if i < 3 else "a"
        yield _fill(path, ink, .12 + (i % 3)*.065)
        yield _line(path, ink, .94, 2.05)
    yield _flare(134, 79, "a", 1.18)


def draw(variant):
    if type(variant) is not int or variant not in (1, 2, 3):
        raise ValueError("Expected a neutral ornament index from 1 to 3")
    ornament = (_facets, _agate, _fan)[variant-1]
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(ornament()) + "</g>")
