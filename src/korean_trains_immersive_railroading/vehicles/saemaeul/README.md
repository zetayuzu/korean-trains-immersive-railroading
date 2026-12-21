# Saemaeul standard coach

[Player guide](../../../../docs/trains.md#saemaeul) · [Build and test](../../../../docs/development.md)

The 1990–91 drawings are paired with later blue and yellow stripes. Numbers and destinations are illustrative. Interrupt corrugation around the [raised lettering](../../parts/markings.py).

IR uses casting bounding volume. Keep the floor and couplers in `FRAME_1` and ends, gangways, roof and walls in `SHELL_1`. Putting the roof on the frame raised the frame cost from 35 to 145. The current standard-gauge casting total is 51.

[Build and check](../../../../docs/development.md#build-and-test) with `--only saemaeul_1991`.

Model in metres with forward −X and up +Y. Keep bogies and wheel groups separate.
Use `ALPHA` for translucent glass and `weight_kg` for mass. IR handles braking and motion.

## Sources and scope

- [Figure 4.4 and table 4.2](https://www.codil.or.kr/filebank/original/RK/OTMCRK500436/OTMCRK500436.pdf#page=57) give a 23.03 m body, 23.50 m over couplers, 3 m width, 3.7 m height, 15.9 m pivot spacing, 2.5 m wheelbase and 38 t empty weight. Handles and lamps protrude.
- Compare [side and destination](https://www.ohmynews.com/NWS_Web/View/at_pg.aspx?CNTN_CD=A0002105316), [door and livery](https://cdn-ak.f.st-hatena.com/images/fotolife/t/twinrail/20230111/20230111160306.jpg) and [standard seats](https://commons.wikimedia.org/wiki/File:Saemaeul_Exp._Normal_Seat.jpg) for frames, shell and seating. Underfloor equipment, roof, detail dimensions and interior include estimates. No reference photos or third-party stock files are bundled.
