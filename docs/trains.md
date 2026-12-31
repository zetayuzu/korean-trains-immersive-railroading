# Formations and controls

**English** · [한국어](trains.ko.md)<br>
[Installation](../README.md#installation) · [Gallery](gallery/README.md)

[KTX-I 042](#ktx1) · [KTX-Eum 517](#ktx_eum)<br>
[ITX-Maum 05](#itx_maum) · [ITX-Saemaeul 07](#itx_saemaeul) · [ITX-Cheongchun 06](#itx_cheongchun)<br>
[Diesel 7315](#dl7315) · [Saemaeul](#saemaeul)<br>
[Mugunghwa](#mugunghwa) · [Freight](#freight)

<a id="drive"></a>

## Starting and stopping

In Creative, search for `7315` and place it on level, straight standard-gauge track. In Survival, cast and machine the [parts](#parts), then assemble the vehicle starting with the frame.

1. Right-click the side of the cab with an empty hand to board. Right-click inside to refuel. On KTX and ITX trains, **fuel and start both ends separately**.
2. On the numpad, press `7` to apply the brake and `+` to start the engine. Wait for the temperature to rise above 75°C.
3. Press `4` to release the brake and `8` to move forward. To stop, return to idle with `5` and brake with `7`.
4. To couple, stop completely, release the brake with `4` and reverse slowly with `2`.

If your keyboard has no numpad, open **Options → Controls → Key Binds** and reassign the Immersive Railroading controls.

With independent throttle and reverser controls enabled, use numpad `9` for forward, `6` for neutral and `3` for reverse.

You can also drag the black throttle, yellow reverser and red train brake. Stop and center the throttle and reverser before changing cabs. When parking, apply the brakes at both ends.

### If cars come uncoupled

After loading a world or rejoining a server, pull away slowly and check that the last car follows. Cars can come uncoupled even on straight track. To reconnect them, engage both couplers on clear, level track and gently bring the cars together.

[IR Coupling Fix](https://github.com/zetayuzu/ir-coupling-fix#installation) is an optional patch for IR 1.11.0. It helps prevent cars from separating when adjacent chunks load at different times. For multiplayer, install it only on the server. For single-player, install it locally. The patch won’t reconnect cars that have already separated.

On tight curves, the gangways can appear to separate or overlap even when the cars are coupled.

<a id="ktx1"></a>

## KTX-I 042

Search for `042`. The full 20-car train needs 388 m of straight track plus room for assembly. The second line shows a seven-car version for shorter tracks.

The arrows point toward the nose of each power car (PC), the equipment room on cars 1 and 18, and the doors on the other coaches.

```text
←PC ←1 ←2–9 10→ 11–17→ 18→ PC→
←PC ←1 ←2   10→ 11→    18→ PC→
```

Start in the center with **car 10** and add coaches on both sides. Use car 10 only once. Point the other coaches’ bogies away from car 10. Each pair of adjacent coaches shares one bogie. A coach may look as if it’s floating until you add the next car. For cars 7, 9, 12, 14 and 16, choose the coach marked `끝창` (small end window).

Board beside the KTX logo near the nose. In the coaches you can walk the aisle, but the seats are decorative.

[Photos](gallery/ktx-i.md)

<a id="ktx_eum"></a>

## KTX-Eum 517

Search for `517` to see all six cars. Use at least 151 blocks of straight track. Place cars 1–4 facing the same way and **reverse cars 5 and 6**. The passenger doors of cars 1 and 2 meet at their shared end. Car 5 has its doors at the end nearest car 4.

Board by the cab window and face forward. Press `W` to reach the controls or `S` to enter the passenger compartment.

[Photos](gallery/ktx-eum.md)

<a id="itx_maum"></a>

## ITX-Maum 05

Search for `ITX` and select the four cars marked `ITX-마음 05`. Place them in order on at least 97 blocks of straight track. **Reverse only car 4.** The passenger doors on cars 2 and 3 face car 1.

[Photos](gallery/itx-maum.md)

<a id="itx_saemaeul"></a>

## ITX-Saemaeul 07

Search for `ITX` and choose the cars marked `ITX-새마을 07`. Place cars 1–6 in order on at least 144 blocks of straight track. **Reverse only car 6.** The passenger doors on cars 2–5 face car 1.

[Photos](gallery/itx-saemaeul.md)

<a id="itx_cheongchun"></a>

## ITX-Cheongchun 06

Search for `ITX` and choose the cars marked `ITX-청춘 06`. Place cars 1–8 in order on at least 163 blocks of straight track. **Reverse only car 8.** Check all couplings before departure.

<a id="upper-deck"></a>

### Choose a seat in car 4 or 5

1. While the train is stopped, right-click the middle of the car from outside with an empty hand. You’ll enter the aisle on the upper deck.
2. For an upstairs window seat, left-click the backrest by the window. For an aisle seat, aim at the middle of the closer cushion.
3. For a downstairs window seat, face the window and look steeply down (about 70–72°). Left-click at the near edge of the aisle cushion. If you sit on the upper deck, stand up and aim slightly lower. Aim closer to your feet for a downstairs aisle seat.
4. Left-click your seat again to stand up.

Only regular seats in cars 4 and 5 are selectable. The stairs are decorative.

[Photos](gallery/itx-cheongchun.md#river)

<a id="dl7315"></a>

## Diesel 7315

Board `7315` on the right side of the cab. Numpad `Enter` sounds the horn and `−` rings the bell. Use the black handle below the red train brake to slow the locomotive independently.

[Photos](gallery/7315.md)

<a id="saemaeul"></a>

## Saemaeul

Search for `Saemaeul-ho` and couple the coach to a locomotive such as 7315. Right-click the side with an empty hand to walk the aisle. The seats are decorative.

[Photos](gallery/saemaeul.md)

<a id="mugunghwa"></a>

## Mugunghwa

Search for `Mugunghwa` and couple the coach to a locomotive such as 7315. Right-click the side with an empty hand to walk the aisle. The seats are decorative.

[Photos](gallery/mugunghwa.md)

<a id="freight"></a>

## Freight

Search by car number. Couple freight cars in either direction. The tank car holds one fluid at a time. All other freight cars carry items.

| Car | No. | Capacity |
| --- | --- | ---: |
| Tank car | 40026 | 54,000 mB |
| Cement wagon | 490556 | 27 slots |
| 20 ft flatcar | 70021 | 54 slots |
| 40 ft flatcar | 70101 | 54 slots |
| Gondola | 50051 | 72 slots |
| Hopper | 60051 | 72 slots |

Search for [40026](gallery/freight.md#car-40026) to find the tank car previously numbered 40020. The [cement wagon](gallery/freight.md#car-490556) uses the item loader and unloader. Both cars look the same empty and loaded.

**Shift + right-click** a stationary container flatcar to check its inventory.

On car 70021, the first item adds a 20 ft container. A second appears when 28 slots are in use. Car 70101 shows a single 40 ft container as long as it carries any items.

Loads on 50051 and 60051 rise at **1, 18, 36, 54 and 72 occupied slots**. Adding items to the same stack has no effect. The four bays of 60051 share one inventory. The gondola shows ore and the hopper shows coal regardless of the item you load.

[Photos](gallery/freight.md#loads)

### Automatic loading and unloading

Center the car over the transfer track and activate the equipment only while stopped.

- Pulse an upward-facing dropper below `ITEM_LOADER`. Place a hopper under `ITEM_UNLOADER` pointing down into a storage container.
- Put an Immersive Engineering (IE) metal barrel under `FLUID_LOADER` and set the top face to output. Use IE fluid pipes and a pump under `FLUID_UNLOADER`. Connect the pump’s inlet to the track and its outlet to the top of the receiving barrel. Power the pump with redstone.

<a id="parts"></a>

## Survival parts list

Most standard-gauge cars need one frame, four wheelsets and two bogies, plus the plates listed below.

- Use six wheelsets for 7315.
- Each KTX-I coach except car 10 takes two wheelsets and one bogie.
- Add one engine block to 7315 and to each end of a KTX or ITX set.

| Car | Large plates | Medium plates |
| --- | ---: | ---: |
| 7315 | 15 | 3 |
| Tank car 40026 and cement wagon 490556 | 9 | 0 |
| Container flatcars 70021 and 70101 | 1 | 0 |
| Gondola 50051 | 4 | 0 |
| Hopper 60051 | 6 | 0 |
| Saemaeul | 12 | 0 |
| Mugunghwa | 12 | 0 |
| KTX-I power car | 17 | 2 |
| KTX-I 1, 18 | 12 | 0 |
| KTX-I 2–17 | 9 | 0 |
| KTX-Eum 1, 6 | 19 | 2 |
| KTX-Eum 2, 5 | 16 | 0 |
| KTX-Eum 3, 4 | 15 | 0 |
| ITX-Maum 1, 4 | 18 | 1 |
| ITX-Maum 2, 3 | 15 | 0 |
| ITX-Saemaeul 1, 6 | 18 | 1 |
| ITX-Saemaeul 2–5 | 14 | 0 |
| ITX-Cheongchun 1, 8 | 17 | 1 |
| ITX-Cheongchun 2, 7 | 13 | 0 |
| ITX-Cheongchun 3, 6 | 12 | 0 |
| ITX-Cheongchun 4, 5 | 15 | 0 |

For the Saemaeul coach, IR shows a casting cost of 35 for the frame and 51 including wheelsets and bogies.

<a id="update"></a>

## Updates and recovery

1. Stop the game and server and back up your world. If uninstalling entirely, **remove the vehicles from the world before removing the pack**.
2. Move the previous ZIP and any packs containing the same vehicles outside the game directory. [Install the new version](../README.md#installation).
3. If you can’t join the server, check that the mod versions and pack ZIP match on the server and every client. If that fails, stop the server and restore the previous mods, pack and world backup together.
