# Diesel-electric locomotive 7315

[Player guide](../../../../docs/trains.md#dl7315) · [Build and test](../../../../docs/development.md)

## Prototype and simulation

The [cab texture credits](../../CREDITS.txt) refer to the [OpenBVE DL7315](https://haesangang-0317.tistory.com/153) used in the early prototype and as a reference for the cab layout. The Python builder creates the body and cab using [photos of 7315](https://hnlee6.tistory.com/116) as a reference. No external stock pack is required.

- [Table 4.3](https://www.codil.or.kr/filebank/original/RK/OTMCRK500436/OTMCRK500436.pdf#page=59) gives 20.787 m over couplers, 12.497 m pivot spacing, 3.708 m rigid wheelbase per three-axle bogie and 1.016 m wheels. Separate rotating wheels from bogies. Rails, couplers, axle boxes and lever travel are adapted.
- [Figure 4.10 and table 4.5](https://www.codil.or.kr/filebank/original/RK/OTMCRK500436/OTMCRK500436.pdf#page=61) instead list 132 t and 1,800 hp. We use 3,000 hp and 150 km/h from the comparison table and [7300–7500 series study](https://www.codil.or.kr/filebank/original/RK/OTKCRK180652/OTKCRK180652.pdf#page=95). IR adds fuel to the 124 t base mass. It rounds 9,800 L up to 10,000 mB in buckets, yielding about 132.8 t full.
- Starting effort (330 kN) and fuel efficiency (90) are estimates. Use stock IR physics, lights, exhaust, sounds and controls. The speedometer needle and seven controls follow IR. Two small pressure gauges, battery lamps, number display and fans are static. Safety systems, air circuits and prototype startup are outside scope.

### Reference details

- [Bonghwa–Chunyang side](https://rail.pictures/14962) and [Cheoram–Seungbu front](https://rail.pictures/14963) show 7315 on 7 May 2014. Use the three axle covers, cylinder positions and two sloping links on each side to orient the [bogie](bogie.py). Only the wheelsets spin. Compare the [wheel drawings](https://www.codil.or.kr/filebank/original/RK/OTMCRK501179/OTMCRK501179.pdf#page=126) for the tread profile. The linkage behind the side frame, springs and cable runs are approximations.
- Check the [walkway rail](frame.py) at the intake and ladder [in motion](https://www.youtube.com/watch?v=p1VGGGYM-Xw&t=43s). The chain dips across the ladder opening. The [long hood end](https://www.youtube.com/watch?v=iTaYWWszbfk&t=204s) has number boards on either side of the vertical lights.
- Table 4.3 gives 3.127 × 4.254 m. Cab width is 3.125 m and roof height is 4.25 m above rail. Allow 3.546 × 4.4735 m including mirrors and rooftop equipment. Protrusions and front warnings are estimates.
- Compare the round speedometer, black console and stacked brake valves with the [7100 cab](https://izeproject.tistory.com/29), [7236 cab footage](https://www.youtube.com/watch?v=6r-ig-fYwXY&t=78s) and [DL7315 simulator](https://haesangang-0317.tistory.com/153). Without 7315 shop drawings, handle colors, labels, heights and valve spacing follow gameplay needs.

### Audio

IR 1.11.0 `LocomotiveDieselDefinition` reads `idle`, `running`, `horn` and `bell` under `sounds` and `engine_pitch_range`. The bundled SD40-2 uses Ogg. A sound replacement requires no Java change, but these fields cannot reproduce OpenBVE's multiple notch samples.

The [OpenBVE terms](https://haesangang-0317.tistory.com/153) prohibit commercial use, allow redistribution with credit and permit edits only if the sounds are left unchanged. They list four audio creators. The locomotive recorded, file provenance and independent reuse rights are unclear. Keep stock IR audio. For future samples establish engine number, recording conditions and permissions, then test mono Ogg loops and levels inside and outside under idle, load and horn.

## Editing the model

- The GT26CW in [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846) and S-4 and Am 843 in [Voxel Trains V5](https://www.curseforge.com/minecraft/texture-packs/voxel-trains-ir/files/5336945) use 1/16 grids and flat colors. The GT26CW OBJ spans 26 units. Use 7315 dimensions here. Compare independent gauges and bogies with stock IR 1.11.0 SD40-2.
- The [body](body.py) faces −X with +Y up. [Grid](../../geometry/voxel.py) ranges exclude the upper bound. Overwrite a color or carve with `None`. Hidden faces are removed and same-color quads merged only within one grid. Give overlapping plates such as floors a single owner.
- Center bogies on their pivots. Share `DESK_ORIGIN` between the [desk](cab.py) and IR axes. Use the [glyph grid](../../parts/markings.py) for numbers and logos, textures for warnings, labels and ticks and geometry for shell, frames, vents, seats and console depth.
- Compare the shell, bogies, steps and cab with earlier versions and other IR stock from matched platform and rider cameras. Check hidden text, flicker, moving clearances and assembly costs after bounds changes.

## Check the cab

[Build](../../../../docs/development.md#build-and-test) with `--only kr_dl7315` and [export the GLB](../../../../docs/development.md#inspect-the-pack-in-blender) to `$out`. Hide `SHELL_1` or isolate `BOGEY_FRONT` to inspect clearance. Check visibility, controls, bogie motion on curves, braking and reconnects in game.

After moving controls, optionally run the following test. The first Blender Python download needs over 1 GB of temporary space.

```sh
uv run src/korean_trains_immersive_railroading/vehicles/dl7315/check_view.py "$out/kr_dl7315.glb"
```

The test locates UV label rectangles and uses [Blender ray casting](https://docs.blender.org/api/5.3/bpy.types.Scene.html#bpy.types.Scene.ray_cast) from three positions to find objects covering automatic and independent brake labels. Update coordinates after print changes. Check the actual view, dragging and tooltip overlap in game since the test assumes initial lever angles.
