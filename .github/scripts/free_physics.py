"""Nonliteral studies for emerging physics sections, drawn in a 300 × 96 box."""

from motifs import _fill, _flare, _line


def _fronts():
    # An opening fan. The leading edge catches light just above the centre.
    yield _line("M6 48H55", "b", .82, 2.25)
    yield _fill("M55 48L245 10Q266 37 250 86Z", "b", .07)
    yield _line("M55 48L245 10M55 48L250 86", "c", .62, 1.55)
    yield _line("M55 48L286 31", "b", .94, 2.45)
    yield _line("M55 48L211 62", "b", .56, 1.5)
    for i, r in enumerate((5, 10, 16, 23, 30, 38)):
        x = 55 + 5*r
        d = f"M{x} {48-r}Q{x+6+3*i} {42-i} {x+i} {48+r}"
        yield _line(d, "b" if i < 4 else "a", .98 if i % 2 else .75, 2.85)
    yield _flare(55, 48, "b", 1.16)
    yield _flare(255, 33.5, "a", 1.3)


def _ripples():
    # The long edges of two ripples overlap, leaving the centres quiet.
    yield _line("M6 48C48 48 62 59 103 58", "c", .73, 1.8)
    for x, y, angle, c in ((103, 58, -9, "b"), (199, 38, 7, "a")):
        for i, radius in enumerate((24, 52, 79)):
            yield (f'<ellipse cx="{x}" cy="{y}" rx="{radius}" ry="{9+10*i}" '
                   f'transform="rotate({angle} {x} {y})" class="{c}" stroke="currentColor" '
                   f'stroke-width="{3-.4*i}" opacity="{1-.18*i}"/>')
        yield _flare(x, y, c, .96)


def _trails():
    # An oblique flash with tapered streaks and a much fainter counter-trace.
    yield _line("M6 48C34 48 85 68 141 46", "b", .85, 2.2)
    yield _line("M56 11C109 22 124 80 259 78M119 13Q156 65 234 85", "a", .65, 1.85)
    yield _line("M51 78L253 9M34 70L176 37M128 69L280 15M157 76L244 39",
                "b", .68, 1.9)
    yield _fill("M26 86Q137 51 212 22L277 12L214 29Z", "b", .29)
    yield _fill("M35 81L207 23L258 18L206 30Z", "b", .74)
    yield _line("M35 82L208 26L291 9", "b", .97, 2.85)
    yield _line("M91 86Q200 55 254 37", "a", .95, 2.75)
    yield _flare(208, 26, "b", 1.33)
    yield _flare(178, 60, "a", .96)


_STUDIES = (_fronts, _ripples, _trails)


def draw(variant):
    """Index zero stays with the original wave in the parent selector."""
    if type(variant) is not int or not 1 <= variant <= len(_STUDIES):
        raise ValueError("Expected an integer variant from 1 to 3")
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(_STUDIES[variant - 1]()) + "</g>")
