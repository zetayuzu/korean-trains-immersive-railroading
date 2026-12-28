# Mugunghwa Design Limit coach

[Player guide](../../../../docs/trains.md#mugunghwa) · [Build and test](../../../../docs/development.md)

Model the early Design Limit body from 2000 in later red and blue livery. Number 12541 and Seoul → Busan are illustrative. Car 5 follows the [72-seat example](https://korailtalk.co.kr/319/). This represents the standard saloon before conversion. No individual works drawing for 12541 has been verified.

## Dimensions and appearance

- Railway Vehicle Specifications (철도차량 제원집), V, Passenger Cars, p. 6 gives 23.50 m over couplers, 15.90 m between bogie pivots, a 1.20 m floor, 0.89 m coupler height and 40 t mass. The [body dimensions](https://www.codil.or.kr/filebank/original/RK/OTKCRK160486/OTKCRK160486.pdf#page=46) are 23.03 × 3.20 × 3.70 m. Keep the air conditioning under the floor.
- [Table 3-79, p. 176](https://www.codil.or.kr/filebank/original/RK/OTMCRK001190/OTMCRK001190.pdf?stream=T#page=200) gives a 2.30 m fixed wheelbase and 860 mm wheels for the KT-23. [Bogie photographs](https://www.redaily.co.kr/news/articleView.html?idxno=4222) guide the chevron rubber blocks, air springs and dampers. The discs rotate with the wheels. The side frames and bearings turn with the bogie.
- Viewed from either platform the entrance is on the right. The +X vestibule has a broad window beside the entrance and a narrow frosted pane opposite. At the other end the wall behind the luggage rack is solid. Compare the [early coach](https://giltrain.com/train_passenger_info/?bmode=view&idx=176675704) for the upright grab rails and acrylic racks.
- Each of nine saloon windows spans [two rows](https://korailtalk.co.kr/311/). The 0.98 m pitch, openings, arch and partitions follow photo proportions. IR provides aisle travel with 72 passenger slots. The seats are visual details.
- Compare stripes, roof and lettering with `mugunghwa_limited` in [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) at equal distance and matched framing because lengths differ.

## Review

Recheck Saemaeul after changing [shared wheels, windows or signs](../../parts/coach.py). The [ZIP check](check.py) reconstructs seats from headrest corners. Check both sides for door and window orientation and wheel contact.

After [reviewing the full pack](../../../../docs/development.md#inspect-the-pack-in-blender) isolate the interior and rotating parts. Eight degrees is an example clearance check.

```sh
car="$out/kr_mugunghwa_limit"
uv run studio.py "$car.glb" "$car/cabin" --views angle roof --only 'INTERIOR_*'
uv run studio.py "$car.glb" "$car/turn" --views roof angle --yaw 8 --only 'BOGEY_*' FRAME_1
```
