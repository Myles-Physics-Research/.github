"""Editorial questions keyed by stable repository ID. New work needs no entry here."""

# Rows only set wording, links and first-edition order. Public listing controls membership.
PICKS = {
    1519399309: dict(  # bounce-spectrum-depth
        area="cosmology",
        en="Can the graviton number spectrum tell us how small the universe was at the bounce?",
        zh="从引力子数谱能看出宇宙反弹时的最小尺度因子吗？",
        pdf="manuscript/paper.pdf", lean="lean/Bounce/Comparison.lean",
        chinese=False, checked="2026-12-31T11:40:21Z",
    ),
    1519400740: dict(  # cmb-matched-circles
        area="cosmology",
        en="When can matched circles in the microwave sky distinguish two cosmic topologies?",
        zh="微波背景中的配对圆何时能区分两种宇宙拓扑？",
        pdf="manuscript/paper.pdf", lean="CMB.lean",
        chinese=False, checked="2026-12-31T11:41:54Z",
    ),
    1519484706: dict(  # cyclic-flrw-past
        area="cosmology",
        en="Can a flat cyclic universe extend beyond its past boundary?",
        zh="经历了无穷多次循环的平直宇宙，还能往过去延伸吗？",
        pdf="manuscript/paper.pdf", lean="Cyclic/Classification.lean",
        chinese=True, checked="2026-12-31T13:06:49Z",
    ),
    1519398169: dict(  # milne-signal-dimension
        area="cosmology",
        en="Can signal arrival times tell us how many spatial dimensions a Milne universe has?",
        zh="从信号到达的时间，能推断米尔恩宇宙有几个空间维度吗？",
        pdf="paper/paper.pdf", lean="lean/Milne/Statement.lean",
        chinese=False, checked="2026-12-31T11:39:13Z",
    ),
    1513485718: dict(  # kerr-shadow-geometry
        area="gravity",
        en="How large can a rotating black hole’s shadow be?",
        zh="旋转黑洞的阴影面积能有多大？",
        pdf="manuscript/paper.pdf", lean="lean/Kerr.lean",
        chinese=False, checked="2026-12-30T10:15:13Z",
    ),
    1519482460: dict(  # remnant-ray-memory
        area="gravity",
        en="How late can a black hole radiate and still erase a light signal’s delay?",
        zh="黑洞若要消除光信号的延迟，最晚何时必须释放能量？",
        pdf="manuscript/paper.pdf", lean="LeanAcceptance.lean",
        chinese=True, checked="2026-12-31T13:04:27Z",
    ),
    1513475154: dict(  # isco-pressure-bounds
        area="gravity",
        en="How does the pressure of matter around a static, spherical black hole limit the radius of the innermost stable circular orbit?",
        zh="对于静态球对称黑洞，周围物质的压力怎样限制最内稳定圆轨道的半径？",
        pdf="manuscript/paper.pdf", lean="proof/Boundary.lean",
        chinese=False, checked="2026-12-27T08:04:19Z",
    ),
    1519495770: dict(  # quantum-clock-readout
        area="quantum-mechanics",
        en="Can a quantum clock alone rule out classical phase noise?",
        zh="只看量子钟的读数，能排除经典相位噪声吗？",
        pdf="manuscript/paper.pdf", lean="Lean/Clock/Main.lean",
        chinese=False, checked="2026-12-31T13:17:40Z",
    ),
}
