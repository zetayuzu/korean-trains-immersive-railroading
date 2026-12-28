from korean_trains_immersive_railroading.geometry.mesh import SIDES


def chair(m, d, first, *, pad_group=None, slim_head=False):
    shell, pad, head = (
        ("hide", "leather", "linen") if first else ("back", "seat", "pillow")
    )
    w = 0.535 if first else 0.455
    m.box(shell, 0, 1.486, 0, 0.48, 0.101, w)
    cushion = m.translated((0, 0, 0)) if pad_group else m
    if pad_group:
        cushion.group = pad_group
        # Split off the bolsters. Only the center pad should intercept
        # clicks from the upper aisle towards the lower windows.
        for side in SIDES:
            m.box(pad, -d * 0.039, 1.568, side * (w / 2 - 0.055), 0.491, 0.116, 0.11)
        w_pad = w - 0.22
    else:
        w_pad = w
    cushion.box(pad, -d * 0.039, 1.568, 0, 0.491, 0.116, w_pad)
    m.box(shell, d * 0.224, 1.956, 0, 0.112, 0.866, w, d * 0.136)
    m.box(pad, d * 0.151, 1.981, 0, 0.088, 0.802, w - 0.028, d * 0.124)
    for a in SIDES:
        m.box(
            shell, d * 0.14, 2.255, a * (w / 2 - 0.014), 0.208, 0.275, 0.057, d * 0.053
        )
        m.box(
            "trim" if first else "seam",
            d * 0.025,
            1.709,
            a * (w / 2 + 0.014),
            0.414,
            0.066,
            0.052,
        )
        m.box(shell, d * 0.138, 1.632, a * (w / 2 + 0.014), 0.082, 0.127, 0.043)
    m.box(
        head,
        d * (0.266 if slim_head else 0.222),
        2.292,
        0,
        0.132 if slim_head else 0.287,
        0.253,
        w - 0.128,
        d * 0.048,
    )
    m.box("mist", d * 0.297, 1.935, 0, 0.031, 0.231, w - 0.09, d * 0.032)
    m.box("steel", d * 0.318, 2.061, 0, 0.045, 0.036, 0.067)
    if first:
        m.box("linen", d * 0.084, 1.87, 0, 0.08, 0.27, w - 0.094, d * 0.08)
        m.box("hide", d * 0.105, 1.422, 0, 0.315, 0.183, 0.283)
        m.box("gold", d * 0.32, 2.216, 0, 0.041, 0.021, 0.125)
