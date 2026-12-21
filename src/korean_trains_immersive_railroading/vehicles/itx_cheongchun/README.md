# ITX-Cheongchun 06

[Player guide](../../../../docs/trains.md#itx_cheongchun) · [Build and test](../../../../docs/development.md)

IDs run from `kr_youth_1` to `kr_youth_8`. Distinguish the [rated 402 passengers](https://info.korail.com/info/contents.do?key=1510) from [342 regular seats](https://korailtalk.co.kr/309/). Auxiliary seat distribution is illustrative. Simultaneous occupancy was not tested. Target about 162 blocks, 360 t and 5,364 hp total. Mass and power split, stairs and desk are approximations.

## Seat selection

[IR seat handling](https://github.com/TeamOpenIndustry/ImmersiveRailroading/blob/027ec06ef6539622425c7b44751b62329d526fac/src/main/java/cam72cam/immersiverailroading/entity/EntityRidableRollingStock.java#L60-L94) uses each group's horizontal center and minimum height. Assign 96 regular seats across 4 and 5. The aisle has one height. Stairs are static and lower seats are hard to target through the floor. Auxiliary and single-deck seats are visual.

## Review

- Match the [06 nose](https://commons.wikimedia.org/wiki/File:KORAIL_ITX_36806.jpg) for white front, green shoulders and vertical lights. Check [double-deck sides](https://commons.wikimedia.org/wiki/File:2층_열차.JPG) for entrance steps, staggered windows and green and lower blue stripes. [Stairs](https://commons.wikimedia.org/wiki/File:ITX-청춘_계단.JPG) split in opposite directions at the ends.
- Compare roof, window heights and clearance with NS VIRMm ABv3/4 by Foxy Floofy and SebastianD334 in [Voxel Trains IR 5.0.1](https://modrinth.com/resourcepack/voxel-trains-ir/version/h0ePtEGa) on the same track. It uses invisible seat parts. Here the backrests and cushions define targets. Reference files are excluded.
- Alternate between window and aisle seats in the built ZIP. Check seat IDs, headrest and window frame occlusion and the moving view from the seat itself.
