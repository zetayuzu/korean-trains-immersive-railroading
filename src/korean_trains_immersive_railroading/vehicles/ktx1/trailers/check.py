"""Check the exported wheel ownership at every KTX-I coach joint."""

from itertools import pairwise
from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import read_model

from .layout import COACHES, FORMATION


def check(archive: ZipFile, fleet: Fleet) -> None:
    ends = {}
    for name, (_, d) in fleet.items():
        car = COACHES[name]
        assert "042" in d["name"] and car.name in d["name"]
        assert d["properties"]["weight_kg"] == (
            47000 if name == "kr_ktx1_end" else 29000
        )
        assert d["passenger"]["slots"] == car.seats
        im, points, g = read_model(archive, d)
        assert im.size == (512, 512) and im.getextrema()[-1] == (100, 255)
        assert all(
            g.get(key) for key in ("FRAME_1", "SHELL_1", "SHELL_2_ALPHA", "INTERIOR_1")
        )
        assert (
            min(y for _, y, _ in points) == 0
            and max(abs(z) for _, _, z in points) < 1.54
        )
        couplers = d["couplers"]
        out = []
        for side, edge, sign in (
            ("front", min(points)[0], -1),
            ("rear", max(points)[0], 1),
        ):
            offset = sign * edge + couplers[side + "_offset"]
            assert abs(offset - car.half) < 1e-5 and couplers[side + "_slack"] == 0
            group = "BOGEY_" + side.upper()
            present = group in g
            assert present == (side == "front" or car.bridge)
            pivot = -d["pivot"][side]
            if not (car.motor and side == "front"):
                assert abs(pivot - sign * offset) < 1e-5
            for i, dx in enumerate((-1.5, 1.5), 1):
                wheel = g.get(group + "_WHEEL_" + str(i))
                assert bool(wheel) == present
                if wheel:
                    x, y, _ = zip(*wheel)
                    assert abs((min(x) + max(x)) / 2 - pivot - dx) < 1e-5
                    assert (min(y), max(y)) == (0, 0.92)
            out.append(present)
        ends[name] = out

    if ends.keys() != COACHES.keys():
        return
    sequence = [
        ("kr_ktx1_" + code.lstrip("-"), code.startswith("-")) for code in FORMATION
    ]
    bogies = [ends[name][::-1] if reverse else ends[name] for name, reverse in sequence]
    assert len(sequence) == 18 and bogies[0][0] and bogies[-1][1]
    for i, (a, b) in enumerate(pairwise(bogies), 1):
        assert a[1] + b[0] == 1, f"Check joint {i}/{i + 1}"
    capacity = [fleet[name][1]["passenger"]["slots"] for name, _ in sequence]
    assert capacity == [
        56,
        25,
        35,
        32,
        55,
        56,
        60,
        56,
        60,
        60,
        56,
        60,
        56,
        60,
        56,
        60,
        56,
        56,
    ]
    assert sum(capacity) == 955
    length = 2 * 22.607 + sum(2 * COACHES[name].half for name, _ in sequence)
    assert abs(length - 388.104) < 1e-5
