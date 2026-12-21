"""Translate dimensions measured from the leading end to IR's centre origin."""


def passenger_area(
    half_length: float, start: float, end: float, *, slots: int, floor: float
) -> dict:
    return {
        "slots": slots,
        "center_x": half_length - (start + end) / 2,
        "center_y": floor,
        "length": (end - start) / 2,
        "width": 0.20,
    }


def traction(*, power_hp: int, tractive_effort_kn: int, max_speed_kmh: int) -> dict:
    """IR models these cab cars as diesel locomotives."""
    return {
        "power_hp": power_hp,
        "tractive_effort_kn": tractive_effort_kn,
        "max_speed_kmh": max_speed_kmh,
        "fuel_capacity_l": 2000,
        "throttle_notches": 16,
        "multi_unit_capable": True,
        "linear_brake_control": True,
        "independent_brake": False,
        "fuel_efficiency_%": 90,
    }
