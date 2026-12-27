# ITX-Maum 05

[Formation](../../../../docs/trains.md#itx_maum) · [Gallery](../../../../docs/gallery/itx-maum.md) · [Build and test](../../../../docs/development.md)

Model the four-car Class 220000 introduced in 2023. Car 4 faces the opposite direction. Both intermediate doors face car 1. The two end cars use the same cab shell but have different saloons.

## Proportions and equipment

- [KORAIL](https://info.korail.com/info/contents.do?key=2732) lists 96.7 m, 3.15 m, 205 t and 2,680 hp per set. Individual masses are estimates of 48.5 t per end car and 54 t per intermediate car. The published maximum is 165 km/h. Use the [150 km/h operating limit, page 14](https://gogx.net/cubic/kgpn199/bf644d72183b43b4824e98efc289491c#page=14).
- The [four-car side elevations, KRCS 24003](https://ecat.korail.com/nsl/nomal/NomalSearchList.do?mtart=1&matnrNumberA=7020977&matnrNumberB=7020980) give 24.60 m plus the 0.25 m inner coupling allowance for each cab car and 23.00 m plus two 0.25 m allowances for each motor car. From the leading coupling plane the bogie centres are at 5.15 and 21.05 m on TC, 3.80 and 19.70 m on M. Measure car 4 from its cab. All four spans are 15.90 m.
- [KORAIL parts 1120926 and 1120927](https://ecat.korail.com/nsl/nomal/NomalSearchList.do?mtart=1&matnrNumberA=1120910&matnrNumberB=1120939) distinguish motor and trailer bogies. Fit motors and gearboxes under 2 and 3. Both types show wheel discs. Use separate rotating wheelsets, steering bogie frames and fixed body brackets. Wheel diameter (860 mm) and wheelbase (2.50 m) follow the ITX-Saemaeul model. Suspension details and clearances are estimates.
- [Front and roof](https://commons.wikimedia.org/wiki/File:KORAIL220000TMU-IBA20240401.jpg), [car sides](https://commons.wikimedia.org/wiki/File:Korail_ITX-MAUM_220000,_Guro_(20241103)_(54220933055).jpg) and [set 05](https://www.korea.kr/news/reporterView.do?newsId=148920516) guide the cab sections. Match the roof at the 5.25 m joint and keep the lining behind the paint. Check the taper of the white stripe below the quarter light, six lenses per side, converging wipers and covered coupler. The cover remains closed when coupled. Use the long central air conditioner on each car and a smaller cab unit on the end cars. The two static collectors fold in opposite directions.
- Follow the four-car [KORAIL seat maps](https://www.korail.com/ticket/train/trainGuide/seatingPlan). The 264 places include 260 chairs. Leave 14A, 14C, 14D and 15A free in car 1. Racks replace 1C/D in car 2 and 16A/B in car 4. Check the [overhead shelves and fittings](https://korailtalk.co.kr/750/) and [baggage storage](https://korailtalk.co.kr/758/). IR passengers stand in the aisle.

## In game

IR simulates traction with a diesel engine at each end, 1,340 hp and an estimated 80 kN each. The shared ITX controls and angled side consoles approximate the [driving desk](https://www.redaily.co.kr/news/articleView.html?idxno=6380). Only the IR widgets are functional. Fuel both ends. On a curve inspect the crew steps, dampers and fixed gangways. After a restart, check both ends of each coupling and move slowly before increasing power.

With IR 1.11.0 on a dedicated server, a coupled pair of four-car sets retained the eight vehicle IDs, positions and fuel on restart. Only the first two cars moved on the first pull. On level track, reversing slowly into the remaining cars reunited all eight cars. Verify movement in both directions after rejoining. Check again when updating IR.
