# ITX-Cheongchun 06

[Player guide](../../../../docs/trains.md#itx_cheongchun) · [Build and test](../../../../docs/development.md)

IDs run from `kr_youth_1` to `kr_youth_8`. Distinguish the [rated 402 passengers](https://info.korail.com/info/contents.do?key=1510) from [342 regular seats](https://korailtalk.co.kr/309/). Auxiliary seat distribution is illustrative. Simultaneous occupancy was not tested. Target about 162 blocks, 360 t and 5,364 hp total. Mass and power split, stairs and desk are approximations.

## Seat selection

[IR seat handling](https://github.com/TeamOpenIndustry/ImmersiveRailroading/blob/027ec06ef6539622425c7b44751b62329d526fac/src/main/java/cam72cam/immersiverailroading/entity/EntityRidableRollingStock.java#L60-L94) uses each group's horizontal center and minimum height. Cars 4 and 5 each have 24 selectable seats on each deck. Only the center cushion of an aisle seat belongs to its seat group. Including the bolsters can intercept clicks intended for the lower deck. Window seats include the backrest. The aisle stays upstairs. The stairs, auxiliary seats and single-deck seats are visual.

## Reference checks

- Use the [06 front view](https://commons.wikimedia.org/wiki/File:KORAIL_ITX_36806.jpg) for the lights, wipers and white center panel. Check the [passing train at 00:25](https://www.youtube.com/watch?v=faxNGVBNnmg&t=25s) for the yellow and red bands meeting between cars 4 and 5. Keep the short window at opposite ends on the two sides.
- Compare the split stairs and low floor with the [2015 layout, PDF page 136](https://www.codil.or.kr/filebank/original/RK/OTKCRK150165/OTKCRK150165.pdf#page=136) and [Korail's virtual tour](https://info.korail.com/site/info/vr/vtour_5/tour.html). The cab and interior reference is set 07. The [seating plan](https://www.korail.com/ticket/train/trainGuide/seatingPlan) lists 30 seats for car 3. Keep that total across nine rows around the accessible space.
- Compare both decks with the NS VIRMm ABv3/4 in [Voxel Trains IR 5.0.1](https://modrinth.com/resourcepack/voxel-trains-ir/version/h0ePtEGa) on the same track. Keep reference assets out of the pack.
- Board each double-decker in the built ZIP. From the center aisle, test both sides and both seat types on each deck. Confirm the car and seat IDs. Check forward, diagonal and side views while stopped and moving.
