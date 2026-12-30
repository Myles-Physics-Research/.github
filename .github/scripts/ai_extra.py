"""Five small AI illustrations in the chapter plate's 300 × 96 coordinates."""

from motifs import _fill, _flare, _line, _n, _pt, _rim


def _dot(x, y, r, color="b", alpha=1):
    return (f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" class="{color}" '
            f'fill="currentColor" opacity="{_n(alpha)}"/>')


def _multimodal():
    # One event aligns across a waveform, a token stream and a grid of patches.
    yield _line("M6 48H29", "c", .76)
    yield _fill("M110 8L141 8L193 89L162 89Z", "a", .105)
    yield _line("M125 9L178 88", "a", .54, 1.9)
    heights = (2, 5, 8, 3, 12, 6, 4, 2, 4, 6, 3, 7, 11, 15, 9, 5,
               12, 4, 2, 3, 6, 3, 7, 10, 6, 4, 2, 6, 9, 13, 5, 8, 4, 2)
    samples = {"a": [], "b": []}
    for i, h in enumerate(heights):
        color = "a" if 11 <= i <= 15 else "b"
        samples[color].append(f"M{41+7*i} {20-h}v{2*h}")
    for color, paths in samples.items():
        yield _line("".join(paths), color, .98, 3.3)
    for start, end in ((41, 60), (74, 83), (97, 120), (135, 167),
                       (182, 194), (208, 236), (250, 272)):
        color = "a" if start == 135 else "b"
        yield _line(f"M{start} 48H{end}", color, .98 if color == "a" else .81, 8.5)
    levels = ("25321114542361255613", "46552263464552236552", "23541352236542334224")
    cells = {}
    for row, values in enumerate(levels):
        for i, value in enumerate(values):
            color = "a" if i in (11, 12) else "b"
            cells.setdefault((color, value), []).append(f"M{37+12*i} {65+9*row}h9v6h-9Z")
    for (color, value), paths in cells.items():
        opacity = .69 + .05*int(value) if color == "a" else .16 + .09*int(value)
        yield _fill("".join(paths), color, opacity)


def _cartpole():
    # A cart moves under a falling pole. The dotted arc follows the tip.
    yield _line("M6 48H41C67 48 65 80 94 80", "c", .74)
    yield _line("M40 80H286", "b", .87, 2.6)
    yield _line("M53 87H108M196 87H254", "c", .46, 1.6)
    yield _line("M113 58H193L185 68H121Z", "b", 1, 2.8)
    yield _fill("M113 58H193L185 68H121Z", "b", .43)
    for x in (129, 177):
        yield _rim(x, 74, 5.5, "b", 1, 2.75)
    yield _line("M153 53V10", "c", .65, 1.7, "2 5")
    yield _line("M114 34A43 43 0 0 1 192 34", "a", .83, 2, "2 5")
    for x, y, weight in ((114, 34, .36), (126, 19.5, .65)):
        yield _line(f"M153 53L{_pt(x,y)}", "b", weight, 3)
        yield _rim(x, y, 5.2, "b", weight, 2)
    yield _line("M153 53L167 12.35", "a", .18, 9)
    yield _line("M153 53L167 12.35", "a", 1, 4.5)
    yield _dot(153, 53, 7.3)
    yield _dot(153, 53, 3.1, "a")
    yield _dot(167, 12.35, 6.3, "a")
    yield _flare(167, 12.35, "a", .68)
    yield _line("M88 40H46L55 31M46 40L55 49", "b", .78, 2.7)
    yield _line("M209 52H260L249 41M260 52L249 63", "a", 1, 3.4)
    yield _line("M219 43H236M219 61H236", "a", .58, 1.85)


def _path():
    # Trace one output back to a single input across the muted network.
    yield _line("M6 48H37", "c", .86, 1.8)
    columns = ((37, (20, 48, 76)), (94, (11, 36, 60, 85)),
               (152, (20, 48, 76)), (211, (11, 36, 60, 85)), (269, (28, 68)))
    trace = (1, 2, 0, 1, 0)
    active = [(_x, ys[i]) for (_x, ys), i in zip(columns, trace)]
    for (x, ys), (x2, zs) in zip(columns, columns[1:]):
        edges = "".join(f"M{x} {y}L{x2} {z}" for y in ys for z in zs if abs(y-z) < 46)
        yield _line(edges, "b", .46, 1.65)
    for (x, rows), index in zip(columns, trace):
        for i, y in enumerate(rows):
            if i != index:
                yield _dot(x, y, 5.5, "b", .74)
    route = "M" + "L".join(_pt(x, y) for x, y in active)
    yield _line(route, "a", .14, 9)
    yield _line(route, "a", .99, 3.65)
    for x, y in active:
        yield _dot(x, y, 6.25, "a")
    yield _rim(152, 20, 12, "a", .95, 2.1)
    yield _rim(269, 28, 10.5, "a", .8, 1.85)
    yield _flare(152, 20, "a", 1.08)


def _retrieval():
    # A single matching line leaves the archive and lands on the result page.
    yield _line("M6 48H24", "c", .8)
    for x, y, alpha in ((24, 32, .48), (39, 28, .67), (54, 24, .86)):
        edge = f"M{x+15} {y-3.25}L{x} {y}v55l15 -3.25"
        yield _fill(edge + "Z", "b", alpha * .19)
        yield _line(edge, "b", alpha, 2.4)
    yield _fill("M69 21L125 9V75L69 87Z", "b", .14)
    yield _line("M125 43V9L69 21V87L125 75V58", "b", .95, 2.7)
    yield _line("M81 36L113 29M81 48L102 43.5M81 73L108 67", "b", .78, 2.8)
    yield _fill("M222 21L278 9V75L222 87Z", "a", .17)
    yield _line("M222 42V21L278 9V75L222 87V56", "a", .97, 2.8)
    yield _line("M234 35L256 30M234 60L266 53M234 72L259 66.5", "a", .58, 2.5)
    route = "M81 61L113 54C145 47 145 17 171 17S202 55 234 48L266 41"
    yield _line(route, "a", .14, 9)
    yield _line(route, "a", 1, 3.7)


def _filter():
    # The outer streams pass through the shield. A barrier stops the middle one.
    yield _line("M6 48H34", "c", .83)
    shell = "M154 7Q169 19 190 20V44Q190 70 154 89Q118 70 118 44V20Q139 19 154 7Z"
    yield _fill(shell, "b", .14)
    yield _fill("M154 7Q169 19 190 20V44Q190 70 154 89Z", "b", .12)
    yield _line(shell, "b", .97, 3.1)
    for y, end in ((27, 17), (69, 79)):
        stream = f"M34 48C61 48 63 {y} 103 {y}H218Q267 {y} 281 {end}"
        yield _line(stream, "b", .1, 8)
        yield _line(stream, "b", .99, 2.8)
        yield _dot(281, end, 4.5)
    yield _dot(34, 48, 4.5)
    yield _line("M34 48H154", "a", .14, 9)
    yield _line("M34 48H154", "a", 1, 3.8)
    yield _line("M155 34V62", "a", 1, 5.3)
    yield _line("M145 40L136 34M145 56L136 62", "a", .86, 2.5)
    yield _flare(153, 48, "a", 1.08)


def draw(variant):
    figures = (_multimodal, _cartpole, _path, _retrieval, _filter)
    if type(variant) is not int or not 0 <= variant < len(figures):
        raise ValueError("Expected an integer from 0 to 4")
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(figures[variant]()) + "</g>")
