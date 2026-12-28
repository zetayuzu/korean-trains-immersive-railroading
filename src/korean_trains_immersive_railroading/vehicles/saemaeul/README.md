# Saemaeul standard coach

[Player guide](../../../../docs/trains.md#saemaeul) · [Build and test](../../../../docs/development.md)

The 1990–91 drawings are paired with later blue and yellow stripes. Numbers and destinations are illustrative. The ribs flatten under the [raised lettering](../../parts/markings.py) to keep the wordmark legible from both diagonals.

IR uses casting bounding volume. Keep the floor and couplers in `FRAME_1` and ends, gangways, roof, walls and skirt in `SHELL_1`. Putting the roof on the frame raised the frame cost from 35 to 145. The current standard-gauge casting total is 51.

[Build and check](../../../../docs/development.md#build-and-test) with `--only saemaeul_1991`.

Model in metres with forward −X and up +Y. [Window spacing](layout.py) sets the pitch of the luggage rack supports and two rows of four seats per window. Check the [interior](interior.py) from the aisle and through both sides of the coach.

Keep the skirt and equipment boxes fixed to the [body](body.py). Turn each [bogie](bogie.py) about its pivot and check the wheel paths against the ends of the longitudinal beams. Test both ends of the coach behind 7315 on a curve.
Use `ALPHA` for translucent glass and `weight_kg` for mass. IR handles braking and motion.

## Sources and scope

- [Figure 4.4 and table 4.2](https://www.codil.or.kr/filebank/original/RK/OTMCRK500436/OTMCRK500436.pdf#page=57) give a 23.03 m body, 23.50 m over couplers, 3 m width, 3.7 m height, 15.9 m pivot spacing, 2.5 m wheelbase and 38 t empty weight. Handles and lamps protrude.
- [MAN side elevation](https://www.codil.or.kr/filebank/original/RK/OTMCRK001190/OTMCRK001190.pdf#page=114) and [table 3-79](https://www.codil.or.kr/filebank/original/RK/OTMCRK001190/OTMCRK001190.pdf#page=200) guide the dropped side frames, axle springs, air suspension and disc brakes. The exact bogie variant and spring positions are estimates. Keep the discs on the rotating wheelsets and the skirt clear of the bogie on curves.
- Compare [side and destination](https://www.ohmynews.com/NWS_Web/View/at_pg.aspx?CNTN_CD=A0002105316), [door and livery](https://cdn-ak.f.st-hatena.com/images/fotolife/t/twinrail/20230111/20230111160306.jpg) and [standard seats](https://commons.wikimedia.org/wiki/File:Saemaeul_Exp._Normal_Seat.jpg) for frames, shell and seating. The [luggage racks and end wall](https://4travel.jp/travelogue/11197195) reflect later interiors. Underfloor equipment, roof fittings and trim dimensions include estimates. No reference photos or third-party stock files are bundled.
