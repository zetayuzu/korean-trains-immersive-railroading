# Freight stock

[Player guide](../../../../docs/trains.md#freight) · [Build and test](../../../../docs/development.md)

## Tank car and cement wagon

Keep the save key `kr_oil_40020`. The 1996 series is represented by **40026**. Use the dark finish, large white number, low dome and two saddle bands in [figure 2-1(e)](https://www.codil.or.kr/filebank/original/RK/OTKCRK180622/OTKCRK180622.pdf#page=123). The photograph and table pair a 12 m body over couplers with a 20.6 t tare. The blue KORAIL diagram shows another car.

For the 2001 series **490556**, use 13.16 m and 22.7 t from the fleet table. Compare [490582 at Cheonan](https://www.youtube.com/watch?v=xlZOb7tJqnQ&t=51s) with [figures 1a–c](https://patents.google.com/patent/KR200319764Y1/ko) for the offset ladders, close middle pair of hatches, discharge and bracing. The boards and pipe runs are estimates from related wagons. The four hatches and handwheels are static.

Use the cast and welded side elevations in [figures 4-4 and 4-5](https://www.codil.or.kr/filebank/original/RK/OTMCRK500299/OTMCRK500299.pdf?stream=T#page=170). Model 860 mm wheels with 1,676 mm spacing on the tank and 1,800 mm on the cement wagon. These are type dimensions. Keep the original pivot offsets. At standard gauge the frame, two bogies and four wheelsets cost 33 and 34 steel respectively. Check both shell costs in game.

## Open mineral wagons

Use the 1997 series 50001–50115 for **50051** (13.95 m, 20.5 t) and the 1996 series 60001–60115 for **60051** (13 m, 23.8 t). These are series values. The blue panels and white lettering represent later KORAIL service. Compare [a passing gondola](https://www.youtube.com/watch?v=XaA080GLeys&t=31s) and [hopper 60107](https://www.youtube.com/watch?v=ScMqlu-UqVQ&t=16s). The exact repaint dates and lettering positions on the two numbered cars are unknown.

- Compare the 12 side panels and pressed ends with [table 4-7 and the three views](https://www.codil.or.kr/filebank/original/RK/OTMCRK500299/OTMCRK500299.pdf?stream=T#page=159). Check the two small doors and locking bars on each side against [the rotary dumper sequence](https://www.codil.or.kr/filebank/original/RK/OTKCRK180598/OTKCRK180598.pdf#page=85).
- Follow [the hopper plan view](https://info.korail.com/site/info/images/contents/cts872_cargo_14.png) for the four bays and end platforms. [Figure 2-1](https://www.codil.or.kr/filebank/original/RK/OTKCRK180622/OTKCRK180622.pdf#page=123) distinguishes eight side doors from the four on ballast wagons. Compare the lower shaft, diagonal braces and four lips per side with [a passing rake](https://www.youtube.com/watch?v=KJeUydm5TEM&t=42s).
- Use the cast truck above as a type estimate for both wagons. Check the brake linkage clear of the rotating wheels. The pivots remain at ±4.65 m and ±4.22 m. The frame and running gear cost 35 and 34 steel respectively. Check both number fields from each platform and compare the steps at the handbrake end.

## Container flatcars

Use the 1997 series 70001–70097 (18.5 t) for **70021** and the 1999 series 70101–70255 (17.5 t) for **70101**. Both are 13.41 m over couplers. These are series values. The two load arrangements represent different uses of a two-TEU wagon. The exact repaint dates and deck openings of these numbered cars are unknown.

- Compare the dropped side sills and covered truck bays with [empty cars at Jiksan](https://www.youtube.com/watch?v=ICS-8jSsMhw&t=7s). Use [later KORAIL service at Dongdaegu](https://www.youtube.com/watch?v=11Rp4UeCQtc&t=15s) for blue paint and white lettering. Check the axlebox springs against the welded truck in [figure 5](https://www.codil.or.kr/filebank/original/RK/OTKCRK200517/OTKCRK200517.pdf#page=17). Keep the 1.80 m wheelbase and ±4.59 m pivots. The frame and running gear cost 35 steel per car at standard gauge.
- Align the outside corner castings of the 6.058 m boxes with those of the 12.192 m box. Check the middle supports under the two inner corners. The door rods, hinges and [identification marks](https://www.bic-code.org/marking-of-containers/) belong to each load. KRL and the serials are fictional.
- Both cars use 9 × 6 slots. Load one item, fill that stack, then test 27 and 28 occupied slots in both directions. Only 70021 adds a second box at 28. On 70101 the long box stays visible until the last item leaves.

## Load display

Use a 12 × 6 inventory on 50051 and 60051. This sits between IR 1.11.0 USRA 55t (90 slots) and the container flats (54), with four equal steps independent of real tonnage. The four hopper bays share one inventory. Discharge plates are static.

With `show_current_load_only`, show the highest reached `CARGO_FILL` threshold. Test 0, 1, 18, 36, 54 and 72 occupied slots. One item and 64 in one slot look the same. The maximum at 64 per stack is 4,608. Keep the ore and coal palettes independent of item type.

## References

Compare [KORAIL resources](https://info.korail.com/info/contents.do?key=872), [flat](https://info.korail.com/site/info/images/contents/cts872_cargo_01.png), [bulk](https://info.korail.com/site/info/images/contents/cts872_cargo_09.png), [tank](https://info.korail.com/site/info/images/contents/oil_tanker.png), yard photos and the [fleet table](https://www.namu.moe/w/한국철도공사/화차/현황) for length and tare. Numbers identify models. Height, hatches, ladders, plumbing, wheelbase and bogies approximate the types for block scale and IR rotation.

Compare the military flat in [Korea Voxel v027-light](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack) for frame ends, CP Carga Sgnss in [Voxel Trains IR 5.0.1](https://modrinth.com/resourcepack/voxel-trains-ir/version/h0ePtEGa) for independent load groups and Uacns 932 for dry powder and walkways. Follow IR Tank US 2 for fluids. No external geometry or textures are included.

## Checks

[Build and check](../../../../docs/development.md#build-and-test) all six types with `--only freight`. Blender shows all load groups. Check that `CARGO_FILL_51` appears alongside `CARGO_FILL_1` on 70021 in game. Both disappear on unloading.

Compare Karma's Eaos-x 051 bracing, Bossk's BNSF gondola (20 and 100%) and CaptainSkipper's Falns 121 (10, 50 and 100%) from Voxel Trains IR 5.0.1. Start at 1% here to show residual cargo.

## Transfer test

Test the [loading procedure](../../../../docs/trains.md#freight) with the target centered over the track.

For high-volume item transfer, external equipment can interact with the rail item handler directly.

In IR 1.11.0 with UMC 1.3.1, default IE metal and wooden barrels alone under the track did not load automatically. Track fluid readings mirror the stopped tank. Count this fluid only once.
