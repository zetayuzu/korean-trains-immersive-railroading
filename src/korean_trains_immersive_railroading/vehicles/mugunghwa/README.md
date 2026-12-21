# Mugunghwa Design Limit coach

[Player guide](../../../../docs/trains.md#mugunghwa) · [Build and test](../../../../docs/development.md)

Use the 2000 body with later red and blue livery. Number 12541, car 3 and Seoul → Busan are illustrative.

## Dimensions and appearance

- Railway Vehicle Specifications (철도차량 제원집), V, Passenger Cars, p. 6 gives 23.50 m over couplers, width 3.20 m, roof 3.70 m, pivot spacing 15.90 m, floor 1.20 m, coupler height 0.89 m, wheel diameter 0.86 m, 40 t and 72 seats. The air conditioning sits below the floor.
- Compare [dimensions](https://www.codil.or.kr/filebank/original/RK/OTKCRK160486/OTKCRK160486.pdf#page=46) and [figures 4.5–4.6](https://www.codil.or.kr/filebank/original/RK/OTMCRK500436/OTMCRK500436.pdf#page=58). Body length is 23.03 m. Without the original drawings for 12541, estimate 2.50 m wheelbase from Saemaeul figure 4.4 and table 4.2.
- Match [Design Limit photos](https://www.redaily.co.kr/news/articleView.html?idxno=4222) for the right-hand door on each side, opposite narrow window, KT-23 air springs and rubber supports, arched ceiling, teal racks and orange gangway door. Use [two rows per window](https://korailtalk.co.kr/311/) across nine windows. The 0.98 m pitch, openings, cabinets and partitions follow photo proportions and game views.
- Compare stripes, stepped roof and lettering with `mugunghwa_limited` in [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) at equal distance and matched framing because lengths differ. No external models, photos or textures are bundled.

## Review

Recheck Saemaeul after changing [shared wheels or signs](../../parts/coach.py). The [ZIP check](check.py) reconstructs seats from headrest corners. Check both sides for door and window orientation and wheel contact.

After [reviewing the full pack](../../../../docs/development.md#inspect-the-pack-in-blender) isolate the interior and rotating parts. Eight degrees is an example clearance check.

```sh
car="$out/kr_mugunghwa_limit"
uv run studio.py "$car.glb" "$car/cabin" --views angle roof --only 'INTERIOR_*'
uv run studio.py "$car.glb" "$car/turn" --views roof angle --yaw 8 --only 'BOGEY_*' FRAME_1
```
