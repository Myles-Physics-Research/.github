"""Three abstract plates for AI headings without a dedicated illustration."""

from motifs import _fill, _flare, _line, _n, _pt, _rim


def _slices():
    # Equal, horizontal tensor slices. One cell on the top face is active.
    yield _line("M6 48H66M236 48H281", "c", .66, 1.8)
    for y, opacity in ((65, .62), (50, .84)):
        edge = f"M65 {y}l86 23l86 -23"
        yield _fill(edge + "v-7l-86 23l-86 -23Z", "b", .12)
        yield _line(edge, "b", opacity, 2.75)
    plane = "M65 35L151 12L237 35L151 58Z"
    yield _fill(plane, "b", .11)
    for i in (1, 2, 3):
        x, y = 21.5*i, 5.75*i
        yield _line(f"M{_pt(65+x, 35+y)}l86 -23M{_pt(65+x, 35-y)}l86 23",
                    "b", .56, 1.6)
    yield _line(plane, "b", .98, 2.7)
    tile = "M151 23.5l21.5 -5.75l21.5 5.75l-21.5 5.75Z"
    yield _fill(tile, "a", .81)
    yield _line(tile, "a", .98, 2.3)
    yield _flare(172.5, 23.5, "a", .94)
    for x in (51, 251):
        yield _rim(x, 48, 4.2, "b", .84, 2.6)


def _cloud():
    # An open cloud of samples. A few neighboring points trace a winding locus.
    yield _line("M6 48H32", "c", .76)
    for r, opacity, points in (
        (3.1, .64, ((38, 33), (57, 72), (70, 22), (85, 48), (100, 81), (114, 36),
                    (135, 17), (151, 83), (176, 41), (188, 11), (219, 42), (227, 77),
                    (252, 19), (268, 58), (285, 39))),
        (4.9, .97, ((46, 58), (65, 42), (94, 13), (120, 77), (167, 19),
                    (164, 67), (210, 23), (243, 60), (270, 32))),
    ):
        for x, y in points:
            yield (f'<circle class="b" cx="{x}" cy="{y}" r="{_n(r)}" '
                   f'fill="currentColor" opacity="{_n(opacity)}"/>')
    yield _line("M74 65C119 87 134 8 176 58S235 22 254 39", "a", .74, 2.15, "3 6")
    for x, y in ((74, 65), (98, 68), (126, 51), (176, 58), (204, 74), (230, 53), (254, 39)):
        yield _rim(x, y, 4.7, "a", .97, 3.2)
    yield _rim(149, 41, 11.5, "a", .75, 1.75)
    yield _flare(149, 41, "a", 1.23)


def _stream():
    # A luminous diagonal moves across staggered strips of data.
    yield _line("M6 48H39", "c", .72)
    for i, row in enumerate((
            (96, 123, 147, 179, 192, 216),
            (73, 110, 159, 195, 215, 239),
            (59, 105, 170, 211, 223, 251),
            (39, 92, 181, 225, 242, 282),
            (59, 96, 164, 208, 222, 264),
            (82, 109, 147, 188, 207, 237),
            (98, 119, 141, 178, 191, 212),
    )):
        a, b, c, d, e, f = row
        y = 12 + 12*i
        yield _line(f"M{a} {y}H{b-10}M{e} {y}H{f}", "b", .6, 3.6)
        yield _line(f"M{b} {y}H{c-10}", "b", .93, 5.6)
        yield _line(f"M{c} {y}H{d}", "a", 1, 6.2)
    yield _flare(225, 48, "a", 1.18)


def draw(variant):
    if type(variant) is not int or variant not in (1, 2, 3):
        raise ValueError("Expected variant 1, 2 or 3")
    figure = (_slices, _cloud, _stream)[variant - 1]
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(figure()) + "</g>")
