"""Side lettering and 860 mm standard-gauge wheelsets."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES


def sign(m, label, x, y, z, w, h):
    m.face(
        label,
        (x - w / 2, y - h / 2, z),
        (x + w / 2, y - h / 2, z),
        (x + w / 2, y + h / 2, z),
        (x - w / 2, y + h / 2, z),
        reverse=z < 0,
        flip=z < 0,
    )


def wheelset(m, a):
    m.cylinder("iron", a, 0.43, 0, 0.099, 2.324)
    for s in SIDES:
        m.cylinder("rim", a, 0.43, s * 0.754, 0.43, 0.122, steps=32)
        m.cylinder("dark", a, 0.43, s * 0.814, 0.39, 0.025, steps=32)
        m.cylinder("steel", a, 0.43, s * 0.84, 0.201, 0.057)
