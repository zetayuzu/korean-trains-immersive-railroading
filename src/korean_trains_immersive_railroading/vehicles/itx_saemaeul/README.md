# ITX-Saemaeul 07

[Player guide](../../../../docs/trains.md#itx_saemaeul) · [Build and test](../../../../docs/development.md)

Cars 2, 4 and 5 have motor bogies. Cars 2 and 5 carry pantographs towards opposite ends of the train. The IR diesel ends provide about 4,000 hp combined with a 150 km/h limit. No electrical circuit or prototype effort curve. Pantographs, doors, wipers, signs and seating are static. Use IR aisle bounds.

## Persistence

On a dedicated server with IR 1.11.0, set 07 can reload as two groups of three even when the gangways touch and the fuel and positions are unchanged. This also occurred when reloading the original pack without upgrading. Check the coupling between cars 3 and 4 and confirm that all six cars move together before departure.

Fixed gangways can open outside a tight bend and overlap inside. Check straight platforms and broad curves.

## References

- [KORAIL specifications](https://info.korail.com/info/contents.do?key=1507), [formation](https://info.korail.com/site/info/images/contents/cts1507_img02.jpg) and [general data](https://www.srail.or.kr/editor/2022/09/27/file2.pdf#page=76) give 24.505 m cab cars, 23.5 m intermediate cars, 143.01 m total, 3.15 m width, 860 mm wheels and 2.5 m wheelbase. Pantographs belong on 2 and 5. Pivot positions, suspension details and the nose sections are estimates.
- KORAIL glass part numbers 1103441 and 1103440 give a 1,590 × 810 mm window, 1103439 a 630 × 810 mm window and 1114089 a 470 × 810 mm door pane with a 145 mm corner radius. Use these as the outlines before adding seals. The windscreen follows the rake of the cab. The roof radius and quarter windows are fitted by eye.
- Compare the [manufacturer’s view](https://www.hyundai-rotem.co.kr/image/2023/4/20230403053611007289.jpg) for the hatch and lamp contours with [set 07 at Suwon](https://www.youtube.com/watch?v=koBYC-nX01w&t=37s) for markings. On the filmed side the destination display sits in the dark band on cars 1, 3 and 6 and below it on 2, 4 and 5. The model repeats this arrangement on the far side.
- Use the ITX-Saemaeul tab in the [KORAIL seat map](https://www.korail.com/ticket/train/trainGuide/seatingPlan). Car 3 has power-chair spaces 1A and 2D and wheelchair spaces 2A and 3D. With 372 regular seats this gives 376 places. Match [navy seats, white headrests and overhead shelves](https://commons.wikimedia.org/wiki/File:ITX-Saemaeul_Interiror.jpg). Simplify service areas with closed partitions.
- Compare [07 broadside](https://commons.wikimedia.org/wiki/File:ITX-Saemaeul_iso.jpg), [front](https://commons.wikimedia.org/wiki/File:ITX-Saemaeul.jpg), [crew door, interior and entrances](https://korailtalk.co.kr/168/) and [desk](https://www.news1.kr/photos/846952). Check hidden signs and lamps in footage from [Yeongdeungpo](https://www.youtube.com/watch?v=lbyESB7dYrw), [Gimcheon](https://www.youtube.com/watch?v=a0vAJu4zNQc) and [Jochiwon](https://www.youtube.com/watch?v=wLvglunB3mQ). Align the red line and silver ITX wordmark on one grid. Use the shared KORAIL mark by the doors and fonts for numbers and destinations.
- ITX-Maum from [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) is a different train used for platform-distance comparison only. No reference files are bundled.

## Review

In the [studio](../../../../docs/development.md) check both sides of both cabs. The first passenger window overlaps the logo horizontally and the white stripe rises to the second window. Intermediate logos fit between the last window and bellows. Only the inner door panel is red. Glazing is a tall rounded rectangle. Use the common ITX shell section, glazing, bogies and interior fittings. Keep the cab sections, door positions and livery in this family. Check the wiper assembly, paired headlamps and two round lower grilles. The open passage may expose the background in isolation. Recheck controls and forward visibility with all six cars in game.
