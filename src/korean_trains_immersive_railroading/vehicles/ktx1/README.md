# KTX-I 042

[Player guide](../../../../docs/trains.md#ktx1) · [Build and test](../../../../docs/development.md)

## Coach design

See the [20-car formation](https://info.korail.com/info/contents.do?key=847). Nine IR definitions cover both power cars and all 18 coaches.
Railway Vehicle Specifications (철도차량 제원집), high-speed drawings, p. 2 and [vehicle analysis](https://www.scribd.com/document/786768482/Yang-2016) give 21.845 m end coaches with 18.3 m pivot spacing and 18.7 m intermediate coaches. Simplify shoulders and roof within 2.904 × 3.484 m. Compare [bogie close-up](https://commons.wikimedia.org/wiki/File:Ktx_truck.jpg) and [side view](https://commons.wikimedia.org/wiki/File:KTX-I_2019-12-01.jpg) with [springs, dampers, discs and bellows](trailers/build.py). Adjust scale and color for visibility.

The [open first-class door](https://bando17.livedoor.blog/archives/52096699.html) and [Seoul standard-class door](https://commons.wikimedia.org/wiki/File:KTX-I_with_door_opened_in_Seoul_Station.jpg) show the wide number stripe on the fixed body. Keep the closed silver door with the blue window band and a narrow painted closing edge. Use red for cars 2–4 and teal elsewhere.

From [set 040](https://commons.wikimedia.org/wiki/File:KTX-I_2019-12-01.jpg) use raised roofs and three intakes on 1 and 18, a blank section on 2 and small end windows on 3, 5, 7, 9, 10, 12, 14 and 16 on both sides. These are estimates for 042. [Seating](https://korailtalk.co.kr/299/) leaves the entrance of 2 clear and puts three seats in the first row of 5.

[KORAIL plan](https://www.korail.com/ticket/train/trainGuide/seatingPlan), [car 5 conversion](https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&key=911&nttNo=6680), [capacities](https://librewiki.net/wiki/KTX_%28%EC%B0%A8%EB%9F%89%29), [first class](https://commons.wikimedia.org/wiki/File:KTX-I_first_02.jpg) and [standard class](https://commons.wikimedia.org/wiki/File:KTX-I_2nd_class_renovation.jpg) support 979 places after conversion. Seats and wheelchair spaces are visual. IR models capacity and walking bounds, without seat selection or inter-car passage.

[Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) attaches an articulated bogie to one neighbor. The SLT in [Voxel Trains V5 1.14](https://modrinth.com/resourcepack/voxel-trains-ir/version/PwFk9VUq) uses standalone bogies with zero slack. Combine one-sided ownership and zero slack to keep 20 vehicles. IR 1.11.0 simulates each body independently without a shared load-bearing joint. Offset couplers inward from protruding geometry to the pivot. The [layout](trailers/layout.py) and [checks](trailers/check.py) detect gaps and duplicates.

## Power car

Compare the same high-speed drawing with [table 4](https://www.jcoseik.or.kr/articles/xml/Z7NO/) and the [formation](https://www.codil.or.kr/filebank/original/RK/OTMCRK500436/OTMCRK500436.pdf#page=63). Body dimensions are 22.607 × 2.814 × 4.10 m plus protruding handles and louvers. Use 14 m pivot spacing, 3 m wheelbase and 0.92 m wheels. Estimate 5.5 m from nose to front bogie.

Compare [042 at Guro](https://commons.wikimedia.org/wiki/File:Korail_KTX-I%2C_Guro_%2820240403b%29_%2854219627407%29.jpg), [close-up](https://commons.wikimedia.org/wiki/File:KTX_Engine.JPG), [front](https://commons.wikimedia.org/wiki/File:KTX-1.jpg) and [side](https://commons.wikimedia.org/wiki/File:KTX-I_2019-12-01.jpg) with the [nose sections](body.py). Adjust height, width and shoulder curvature independently on a roughly 31 mm grid. Keep sloped glass with stepped trim and light recesses. Use PC01 in [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) only for in-game comparison. No external files are included.

Simplify [cab](https://www.fnnews.com/news/201304281729405979) labels for IR visibility. The speedometer follows IR. Center lamps are decorative. Numbers and livery illustrate the type without targeting a specific maintenance date.

## Operating assumptions

Four of twelve motors give 4,520 kW or roughly 6,061 hp. Assume one third of 382 kN, about 127 kN starting effort. Use 66 t empty plus fuel based on [17 t axle load](https://openjicareport.jica.go.jp/pdf/12154662.pdf#page=157). The 16 notches, consumption and 300 km/h limit are settings. Actual top speed was not measured.

Both power cars need fuel and starting. IR treats the end coaches as unpowered, with no compensation for their missing traction. Estimate 47 t per end coach and 29 t per intermediate coach.

The full `npm run studio` checks [both seat views](check_view.py). Use Blender to identify obstructions if the sill hides instruments again. Confirm actual rider position, instruments and curve gaps in game.
