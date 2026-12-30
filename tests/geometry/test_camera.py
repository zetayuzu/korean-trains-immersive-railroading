"""Yard teleports take feet coordinates while the shot list specifies eye height."""

import pytest

from korean_trains_immersive_railroading.yard import VIEWS, camera


def test_camera_tracks_the_coupler_at_player_eye_height():
    for view, (dx, eye, dz, yaw, pitch) in VIEWS.items():
        x, y, z, heading, tilt = camera(view, 0.5, -57.6317, 16)
        assert (x - 0.5, y + 1.62 + 57.6317, z - 16) == pytest.approx((dx, eye, dz)), (
            view
        )
        assert (heading, tilt) == (yaw, pitch), view
