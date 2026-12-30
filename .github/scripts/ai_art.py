"""Small, static AI figures for the 300 × 96 chapter plates."""

from math import cos, pi, sin

from motifs import _line, _pt, _flare, _fill, _rim, _n


def _projection():
    # A cube's near edge projects upside down through the pinhole onto a pixel plane.
    yield _line("M6 48H38", "c", .72)
    yield _fill("M97 32L157 48L97 64Z", "b", .14)
    yield _fill("M157 48L247 24V72Z", "a", .13)
    yield _line("M97 48H212", "c", .56, 1.5, "3 6")
    yield _line("M97 64L157 48L247 24", "b", .93, 2.1)
    yield _line("M97 32L157 48L247 72", "a", .96, 2.45)
    for cap in ("M153 15H161V32L157 38L153 32Z", "M153 81H161V64L157 58L153 64Z"):
        yield _fill(cap, "b", .24)
        yield _line(cap, "b", .92, 1.9)
    yield _fill("M38 32L67 16L97 32L67 48Z", "b", .32)
    yield _fill("M38 32L67 48V80L38 64Z", "b", .14)
    yield _fill("M67 48L97 32V64L67 80Z", "a", .14)
    yield _line("M38 32L67 16L97 32V64L67 80L38 64ZM38 32L67 48L97 32M67 48V80",
                "b", .99, 2.8)
    yield _line("M67 16L97 32L67 48", "a", .95, 2.8)

    def cell(i, j):
        return f"M{_pt(212 + 14*i, 23 - 3*i + 13*j)}l14 -3v13l-14 3Z"

    for i, j, c, alpha in ((2, 0, "b", .65), (3, 1, "b", .34), (1, 1, "b", .34),
                           (1, 3, "a", .35), (3, 3, "a", .35), (2, 4, "a", .76)):
        yield _fill(cell(i, j), c, alpha)
    for i in range(1, 5):
        yield _line(f"M{_pt(212 + 14*i, 23 - 3*i)}v65M212 {_n(23 + 13*i)}l70 -15",
                    "b", .64, 1.55)
    yield _line("M212 23L282 8V73L212 88Z", "b", .95, 2.55)
    yield _line(cell(2, 4), "a", 1, 2.2)
    yield _flare(157, 48, "b", .91)
    yield _flare(247, 74, "a", 1.08)


def _clusters():
    # Two independently connected groups share just one bridge.
    yield _line("M6 48H39", "c", .74)
    yield _line("M110 31C130.5 31 142.5 39.5 154.5 48", "b", .97, 3.2)
    yield _line("M154.5 48C166.5 56.5 178.5 65 199 65", "a", .97, 3.2)
    for c, points, faces in (
        ("b", [(39, 48), (66, 13), (78, 46), (61, 77), (110, 31), (124, 70)],
         ((0, 1, 2), (0, 2, 3), (1, 4, 2), (2, 4, 5), (2, 5, 3))),
        ("a", [(184, 23), (228, 12), (237, 46), (244, 82), (199, 65), (279, 34)],
         ((0, 1, 2), (0, 2, 4), (1, 5, 2), (2, 5, 3), (2, 3, 4))),
    ):
        edges = set()
        for j, face in enumerate(faces):
            path = "M" + "L".join(_pt(*points[k]) for k in face) + "Z"
            yield _fill(path, c, (.12, .04, .2, .08, .15)[j])
            for i, a in enumerate(face):
                edges.add(tuple(sorted((a, face[i-1]))))
        for hub, alpha, width in ((False, .7, 1.9), (True, .97, 2.6)):
            path = "".join(f"M{_pt(*points[a])}L{_pt(*points[b])}"
                           for a, b in sorted(edges) if (2 in (a, b)) == hub)
            yield _line(path, c, alpha, width)
        for i, (x, y) in enumerate(points):
            radius = 7.5 if i in (2, 4) else 4.8
            yield (f'<circle cx="{x}" cy="{y}" r="{_n(radius)}" class="{c}" '
                   'fill="currentColor"/>')
        yield _rim(*points[2], 11, c, .75, 1.8)
        yield _flare(*points[4], c, 1.27)


def _spectrum():
    # A Hann window turns each of the three tones into three adjacent bins.
    tones = ((5, 1), (8, .68), (11, .34))
    samples = []
    for i in range(65):
        phase = pi * i / 32
        value = sum(level * sin(k * phase) for k, level in tones)
        samples.append(value * (1 - cos(phase)) / 2)
    scale = 34 / max(samples)
    wave = "M18 48" + "".join(f"L{_pt(18 + 2.1*i, 48 - scale*v)}"
                              for i, v in enumerate(samples[1:], 1))
    yield _line("M6 48H18", "c", .8)
    yield _line("M18 48H152.4", "b", .47, 1.45, "3 5")
    yield _fill(wave + "Z", "b", .14)
    yield _line(wave, "b", .98, 2.75)
    yield _line("M152.4 48C175 48 151 80 176 80H290", "c", .75, 1.9)
    for k, level in tones:
        for offset in (-1, 0, 1):
            x = 182 + 12*(k + offset - 4)
            h = level * (29 if offset else 58)
            bar = f"M{x-3.5} 80v-{_n(h)}h7v{_n(h)}Z"
            yield _fill(bar, "a", .26 if offset else .74)
            yield _line(bar, "a", .93, 1.6)
    yield _flare(194, 22, "a", 1.08)


def _terrain():
    # Scattered blue samples resolve into the ridgelines of a faceted landscape.
    yield _line("M6 48H30", "c", .72)
    for size, alpha, points in (
        (2, .64, ((32, 21), (36, 68), (54, 29), (55, 56), (72, 73), (70, 13),
                  (85, 42), (93, 83), (101, 17), (116, 59), (121, 27), (138, 18))),
        (3, .98, ((30, 48), (48, 13), (44, 36), (51, 79), (67, 45), (78, 27),
                  (73, 61), (95, 62), (108, 45), (114, 77), (129, 60), (139, 39))),
    ):
        grain = f"l{size} -{size}l{size} {size}l-{size} {size}Z"
        yield _fill("".join(f"M{x-size} {y}{grain}" for x, y in points), "b", alpha)
    yield _line("M78 27L108 45L121 27M73 61L114 77L129 60M95 62L108 45",
                "b", .77, 2.4, "2 7")
    yield _line("M108 45L129 60L139 39L154 44M114 77L143 79H157",
                "b", .86, 2.2)
    yield _fill("M129 60L173 28L190 47L157 79H143Z", "b", .16)
    yield _line("M129 60L173 28L190 47M143 79L173 28", "b", .97, 2.55)
    yield _fill("M157 79L220 17L289 79Z", "a", .12)
    yield _fill("M157 79L220 17L205 56Z", "a", .33)
    yield _fill("M205 56L220 17L251 79Z", "a", .24)
    yield _line("M143 79H289L220 17L157 79", "a", 1, 2.8)
    yield _line("M157 79L205 56L220 17L251 79L205 56L193 79M251 79L263 56",
                "a", .86, 1.9)
    yield _flare(220, 17, "a", .9)


def _route():
    # The 14 by 5 maze is a tree. The highlighted corridor is its unique solution.
    yield _line("M6 48H26", "c", .78)
    yield _line("M38 40V8H262V40M38 56V88H262V56", "b", .99, 2.9)
    walls = (
        "M38 24H54M70 24H86M134 24H150M166 24H198M230 24H262"
        "M38 40H54M70 40H102M118 40H134M150 40H166M198 40H214M246 40H262"
        "M70 56H102M118 56H134M150 56H182M198 56H230M246 56H262"
        "M118 72H134M150 72H166M198 72H214"
        "M54 56V88M70 56V88M86 24V56M86 72V88M102 24V40M102 72V88"
        "M118 8V40M118 72V88M134 8V24M134 40V56M166 40V88M182 40V56"
        "M182 72V88M198 8V24M198 56V72M214 8V24M214 40V56M230 24V72M246 72V88"
    )
    yield _line(walls, "b", .83, 2.55)
    yield _line("M26 48H62V16H110V64H142V32H190V80H238V48H282", "a", 1, 3.85)
    yield _rim(26, 48, 5.3, "a", 1, 2.4)
    yield _flare(282, 48, "a", .99)


def draw(variant):
    figures = (_projection, _clusters, _spectrum, _terrain, _route)
    if type(variant) is not int or not 0 <= variant < len(figures):
        raise ValueError("Expected an integer from 0 to 4")
    return ('<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(figures[variant]()) + "</g>")
