"""Small visual vocabulary for directions without a subject-specific drawing."""

from math import sin, cos, pi
from motifs import _line, _rim, _flare, _n, _pt


def _phase():
    # The same spin lattice at progressively lower disorder.
    yield _line("M6 48 H27 M99 48 H121 M193 48 H215", 'c', .58)
    fronts = (("aba", "bab", "abb"), ("bba", "baa", "aaa"), ("aaa",)*3)
    for x, state in zip((38, 132, 226), fronts):
        for r, row in enumerate(state):
            for c, color in enumerate(row):
                u, v = x + c*26, 20 + r*28
                up = color == 'a'
                path = "v-17m-6 6l6-6 6 6" if up else "v17m-6-6l6 6 6-6"
                yield _line("M"+_pt(u, v+(8.5 if up else -8.5))+path, color, 1, 2.65)


def _rays(field):
    # Neutral sketches are reserved for repeated terms outside the dictionary.
    near = 110
    yield _line("M6 48 H43", "c", .68, 1.5)
    if field == 'AI':
        for i in range(7):
            y = 48 + (i-3)*10
            z = 48 + (i-3)*4
            target = 48 + (i*3 % 7-3)*11
            c = 'a' if i in {0, 3} else 'b'
            yield _line(f'M43 48 C70 48 72 {y} 93 {y} S{near} {z} 163 {z} C202 {z} 215 {target} 268 {target}', c, .76, 1.7)
            yield _rim(93, y, 2.5, c)
            yield _rim(268, target, 3.2, c, 1, 2.6)
        yield _flare(163, 48, 'a', .92)
    elif field == 'Math':
        for i in range(15):
            dx = 47+15.5*i
            v = -13*sin(pi*i/7)
            angle = (7-i)*.085
            h = 17+6*cos(i*.76)
            c = 'a' if i>=9 else 'b'
            x = sin(angle)*h
            y = cos(angle)*h
            yield _line('M'+_pt(dx-x,48+v-y)+'L'+_pt(dx+x,48+v+y),c,.5,1.7)
            for s in (1,-1):
                yield _rim(dx+s*x,48+v+s*y,1.9,c,1,1.8)
    else:
        for i in range(-3,4):
            peak = -(26+i*8)
            yield _line(f'M43 48 C{near-35} 48 {near} {_n(48-peak)} 173 48 S241 {_n(48+peak)} 284 48',
                        'b' if i<1 else 'a',.96 if i in (-2,3) else .56,2.35 if i in (-2,3) else 1.5)
        yield _flare(173,48,'a',1.18)


def draw(field, variant):
    if variant > 0:
        if field == 'AI':
            import free_ai as study
        elif field == 'Math':
            import free_math as study
        else:
            import free_physics as study
        return study.draw(variant)
    source = _phase() if variant == -1 else _rays(field)
    return '<g fill="none" stroke-linecap="round" stroke-linejoin="round">' + ''.join(source) + '</g>'
