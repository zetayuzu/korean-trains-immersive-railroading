# KTX-I 042

[Player guide](../../../../docs/trains.md#ktx1) · [Build and test](../../../../docs/development.md)

## Coach design

See the [20-car formation](https://info.korail.com/info/contents.do?key=847). Nine IR definitions cover both power cars and all 18 coaches.
Railway Vehicle Specifications (철도차량 제원집), high-speed drawings, p. 2 and [vehicle analysis](https://www.scribd.com/document/786768482/Yang-2016) give 21.845 m end coaches with 18.3 m pivot spacing and 18.7 m intermediate coaches. Simplify shoulders and roof within 2.904 × 3.484 m. Compare [bogie close-up](https://commons.wikimedia.org/wiki/File:Ktx_truck.jpg) and [side view](https://commons.wikimedia.org/wiki/File:KTX-I_2019-12-01.jpg) with [springs, dampers, discs and bellows](../../parts/high_speed.py). Adjust scale and color for visibility.

The [open first-class door](https://bando17.livedoor.blog/archives/52096699.html) and [Seoul standard-class door](https://commons.wikimedia.org/wiki/File:KTX-I_with_door_opened_in_Seoul_Station.jpg) show the wide number stripe on the fixed body. Keep the closed silver door with the blue window band and a narrow painted closing edge. Use red for cars 2–4 and teal elsewhere.

From [set 040](https://commons.wikimedia.org/wiki/File:KTX-I_2019-12-01.jpg) use raised roofs and three intakes on 1 and 18, a blank section on 2 and small end windows on 3, 5, 7, 9, 10, 12, 14 and 16 on both sides. These are estimates for 042. [Seating](https://korailtalk.co.kr/299/) leaves the entrance of 2 clear and puts three seats in the first row of 5.

Use the 18 KTX coach diagrams in the [KORAIL seating plan](https://www.korail.com/ticket/train/trainGuide/seatingPlan) after the [car 5 conversion](https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&key=911&nttNo=6680). Count 953 chairs and two wheelchair spaces in car 2. The two driving cabs are separate from the 955 passenger places. IR uses walking bounds and capacity per car. The chairs and tables are scenery.

| Coaches | Places per car | Layout |
| --- | ---: | --- |
| 1, 18 | 56 | Powered end, 14 rows |
| 2, 3, 4 | 25, 35, 32 | [First class](https://commons.wikimedia.org/wiki/File:KTX-I_first_02.jpg), 2+1 with a short last row |
| 5 | 55 | Three seats in the first row, 13 rows of four, all facing one way |
| 6, 8, 11, 13, 15, 17 | 56 | [Standard class](https://commons.wikimedia.org/wiki/File:KTX-I_2nd_class_renovation.jpg), 14 rows |
| 7, 9, 10, 12, 14, 16 | 60 | 15 rows and a small end window |

Keep the family tables between rows 8 and 9 in the fixed seating layout. Verify [chairs and facing directions](../../../../tests/vehicles/test_ktx1.py) separately from the exported IR slots.

[Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) attaches an articulated bogie to one neighbor. The SLT in [Voxel Trains V5 1.14](https://modrinth.com/resourcepack/voxel-trains-ir/version/PwFk9VUq) uses standalone bogies with zero slack. Combine one-sided ownership and zero slack to keep 20 vehicles. IR 1.11.0 simulates each body independently without a shared load-bearing joint. Offset couplers inward from protruding geometry to the pivot. The [layout](trailers/layout.py) and [checks](trailers/check.py) detect gaps and duplicates.

## Power car

Compare the same high-speed drawing with [table 4](https://www.jcoseik.or.kr/articles/xml/Z7NO/) and the [formation](https://www.codil.or.kr/filebank/original/RK/OTMCRK500436/OTMCRK500436.pdf#page=63). Body dimensions are 22.607 × 2.814 × 4.10 m plus protruding handles and louvers. Use 14 m pivot spacing, 3 m wheelbase and 0.92 m wheels. Estimate 5.5 m from nose to front bogie.

Compare [042 at Guro](https://commons.wikimedia.org/wiki/File:Korail_KTX-I%2C_Guro_%2820240403b%29_%2854219627407%29.jpg), [close-up](https://commons.wikimedia.org/wiki/File:KTX_Engine.JPG), [front](https://commons.wikimedia.org/wiki/File:KTX-1.jpg) and [side](https://commons.wikimedia.org/wiki/File:KTX-I_2019-12-01.jpg) with the [nose sections](nose.py). The cross sections approximate the photographs. Keep the blue taper in the skin and project the hatch seams, grille and lights onto the same surface. Check the junction of the windscreen and side glass from both platforms. Use PC01 in [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) only for in-game comparison. No external files are included.

Use the [KORAIL cab panorama](https://info.korail.com/site/info/vr/vtour_1/vtour/tour.html) and [driver view](https://www.fnnews.com/news/201304281729405979) to check the angled panels on the [desk](desk.py). Both speed pointers follow IR. The smaller gauges, keypad and indicator lamps are decorative. Numbers and livery illustrate the type without targeting a specific maintenance date.

## Operating assumptions

Four of twelve motors give 4,520 kW or roughly 6,061 hp. Assume one third of 382 kN, about 127 kN starting effort. Use 66 t empty plus fuel based on [17 t axle load](https://openjicareport.jica.go.jp/pdf/12154662.pdf#page=157). The 16 notches, consumption and 300 km/h limit are settings. Actual top speed was not measured.

Both power cars need fuel and starting. IR treats the end coaches as unpowered, with no compensation for their missing traction. Estimate 47 t per end coach and 29 t per intermediate coach.

The full `npm run studio` checks [both seat views](check_view.py). Use Blender to identify obstructions if the sill hides instruments again. Confirm actual rider position, instruments and curve gaps in game.
