"""Emit review camera positions or an industrial backdrop. No server connection."""

# Local metres from the front coupler on level track, Minecraft +Z forward.
# Eye height is relative to IR's entity position. Positive yaw turns right.
VIEWS = {
    "nose": (-2.85, 2.76, 2.52, -143, 11),
    "front": (0, 2.26, 4.42, 180, 4),
    "fly": (-7.45, 4.05, 2.02, -131, 10),
    "profile": (-5.75, 2.15, -3.94, -90, 2),
    "approach": (-7.95, 4, 13, -158, 6),
    "platform": (4.5, 2.7, 1, 140, 5),
    "shop": (8, 4, -14, 60, 9),
    "axle": (-4.1, 1, -3.8, -90, 6),
    "badge": (-4.5, 2.1, -3, -90, 8),
    "board": (-3.55, 1.92, -11.75, -90, 6),
    "reverse": (3.55, 1.92, -11.75, 90, 6),
    "aisle": (0, 2.58, -7.75, 180, 9),
    "seat": (-0.32, 2.54, -8.75, 143, 16),
}


def camera(view, x, y, z):
    dx, eye, dz, yaw, pitch = VIEWS[view]
    return (x + dx, y + eye - 1.62, z + dz, yaw, pitch)


def backdrop():
    """Disposable flat test yard only. Track at x=0, rail block y=-58."""
    yield "fill 4 -60 -66 8 -58 45 minecraft:stone_bricks"
    yield "fill 4 -57 -66 8 -57 45 minecraft:smooth_stone_slab[type=bottom]"
    yield "fill 4 -57 -66 4 -57 45 minecraft:sandstone_slab[type=bottom]"
    yield "fill -12 -59 -63 -6 -59 20 minecraft:polished_andesite"
    yield "fill -10 -58 -63 -10 -52 20 minecraft:bricks"
    yield "fill -10 -55 -63 -10 -54 20 minecraft:light_gray_stained_glass"
    yield "fill -11 -51 -63 -8 -51 20 immersiveengineering:sheetmetal_steel"
    for z in range(-62, 20, 8):
        yield f"fill -9 -58 {z} -9 -52 {z} immersiveengineering:steel_scaffolding_standard"
        yield f"fill -9 -58 {z + 1} -9 -57 {z + 3} create:andesite_casing"
        yield f"setblock -8 -56 {z + 2} create:large_cogwheel[axis=x]"
        yield f"setblock -8 -55 {z + 4} create:cogwheel[axis=x]"
        yield f"setblock -8 -52 {z} minecraft:sea_lantern"
        yield f"setblock 4 -58 {z} minecraft:sea_lantern"
