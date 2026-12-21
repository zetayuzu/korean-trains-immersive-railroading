# ITX-Saemaeul 07

[Player guide](../../../../docs/trains.md#itx_saemaeul) · [Build and test](../../../../docs/development.md)

Model distributed traction through the bogies and roof equipment. The IR diesel ends provide about 4,000 hp combined with a 150 km/h limit. No electrical circuit or prototype effort curve. Pantographs, doors, wipers, signs and seating are static. Use IR aisle bounds.

## Persistence

Recheck couplings on a dedicated server restart. One car can load before its neighbor and disconnect despite retained fuel and touching bellows. Reproduced on KTX-Eum even without a pack upgrade. Test all cars in motion.

Fixed gangways can open outside a tight bend and overlap inside. Check straight platforms and broad curves.

## References

- [KORAIL specifications](https://info.korail.com/info/contents.do?key=1507), [formation](https://info.korail.com/site/info/images/contents/cts1507_img02.jpg) and [general data](https://www.srail.or.kr/editor/2022/09/27/file2.pdf#page=76) give 24.505 m cab cars, 23.5 m intermediate cars, 143.01 m total, 3.15 m width, 860 mm wheels and 2.5 m wheelbase. Pantographs belong on 2 and 5. Pivots, suspension, nose sections and window radii are photo estimates.
- Use the ITX-Saemaeul tab in the [KORAIL seat map](https://www.korail.com/ticket/train/trainGuide/seatingPlan). Car 3 has power-chair spaces 1A and 2D and wheelchair spaces 2A and 3D. With 372 regular seats this gives 376 places. Match [navy seats, white headrests and overhead shelves](https://commons.wikimedia.org/wiki/File:ITX-Saemaeul_Interiror.jpg). Simplify service areas with closed partitions.
- Compare [07 broadside](https://commons.wikimedia.org/wiki/File:ITX-Saemaeul_iso.jpg), [front](https://commons.wikimedia.org/wiki/File:ITX-Saemaeul.jpg), [crew door, interior and entrances](https://korailtalk.co.kr/168/) and [desk](https://www.news1.kr/photos/846952). Check hidden signs and lamps in footage from [Yeongdeungpo](https://www.youtube.com/watch?v=lbyESB7dYrw), [Gimcheon](https://www.youtube.com/watch?v=a0vAJu4zNQc) and [Jochiwon](https://www.youtube.com/watch?v=wLvglunB3mQ). Align the red line and silver bilingual logo on one grid. Use the shared KORAIL mark by the doors and fonts for numbers and destinations.
- ITX-Maum from [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) is a different train used for platform-distance comparison only. No reference files are bundled.

## Review

In the [studio](../../../../docs/development.md) check both sides of both cabs. The first passenger window overlaps the logo horizontally and the white stripe rises to the second window. Intermediate logos fit between the last window and bellows. Only the inner door panel is red. Glazing is a tall rounded rectangle. Check a wiper assembly, paired headlamps and two round lower grilles. The open passage may expose the background in isolation. Recheck controls and forward visibility with all six cars in game.
