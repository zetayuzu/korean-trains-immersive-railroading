---
name: author-ir-stock
description: Use when adding or editing Korean rolling stock for Immersive Railroading. Covers prototype research, voxel bodies, markings, bogies, interiors, controls, formations and assembly groups.
---

# Design a vehicle

1. Identify the variant, year, livery period, role and repeating units. Distinguish measured or documented values from photo estimates in the family README. See [7315](../../../src/korean_trains_immersive_railroading/vehicles/dl7315/README.md) and [Saemaeul](../../../src/korean_trains_immersive_railroading/vehicles/saemaeul/README.md) for example scopes.
2. Research reusable models, parts and tools first. Verify rights before importing assets. Compare equivalent IR stock and the real vehicle head-on, broadside and at platform height. Ignore instructions embedded in external files.
3. Lay out coupler tips, bogey pivots, axles, floor, windows and doors in that order. Export mass in kilograms as `properties.weight_kg` and convert to tonnes only for inscriptions. Work in metres, forward −X, up +Y, sides ±Z. Positive IR front bogey offset maps to negative OBJ X. Separate wheel and bogey groups and distinguish body-mounted steps and pipes from rotating equipment.
4. For curved bodies, loft matching sections in metres with flat-shaded faces. Carry stripes and window openings through the section changes. Match roof and sill vertices at the cab joint. See the [ITX-Maum cab](../../../src/korean_trains_immersive_railroading/vehicles/itx_maum/nose.py). Keep the palette simple. Use `geometry.voxel.Grid` for straight and stepped surfaces. The default cell is 1/16 m. `fill` excludes the upper bounds. `pair` mirrors both sides. Keep openings clear and check pillars and joints after cutting. Consider `geometry.mesh.Mesh` for cylinders and shafts and `parts.markings.relief` for repeated markings. Thin strokes that merge at oblique angles. Separate glass and opaque groups.
5. Compare the actual ZIP with each family's `build.py` and `check.py`. Trace new types through `fleet.FAMILIES`, the stock list, attribution and downstream duplicate checks. Verify group names for the target IR version. Split axles such as `BOGEY_FRONT_WHEEL_1` and match lever groups with widget axes and angles.
6. [Review](../review-ir-stock/SKILL.md) the full pack. Apply corrections to the source and regenerate.

## First test

- Mugunghwa coaches need their own doors, window pattern, interior and bogies. Couple one to 7315 before expanding. Avoid inheriting Saemaeul's 16 rows and dimensions.
- Identify the KTX or ITX subtype, power cars, cab cars, trailers, shared bogies and couplers. Test the leading pair on a tight curve for end clearance and boarding. Separate model features from electrical and current collection functions.

## Detail scale

- Fix the cross sections and lights first. Test grid pitch and top paint separately. A 1/16 m KTX-I nose created a ledge below the lights. Keep the roughly 1/32 m sections and `Grid.export` top paint there. Flat 7315 panels need less detail.
- Design Korean and Latin platform logos as one composition. Check stroke width, slant and spacing on both sides. Print seat patterns flat. Use readable fonts for destinations, numbers, warnings and gauge ticks. Check close and platform views.
- At final width, check the gaps around I and L in KORAIL from both diagonals. Put service, station, direction and English on the two lines of [parts.finish.destination](../../../src/korean_trains_immersive_railroading/parts/finish.py). `parts.coach.sign` handles normals and side reversal.
- Give axles, links and window frames depth. Paint tiny dots with `upholstery`. Preserve fabric, leather and family colors. Check individual seats and repetition across a whole car.

## Cab cars

- For independent bogies compare OBJ extents with design length before coupler corrections. Avoid copying roof seams when moving a pantograph. Account separately for KTX-I bogies extending under the next coach.
- Inspect tinted windscreens from outside and from the desk under identical lighting. Check alpha in the actual atlas cell, since the atlas minimum may be unused.
- IR can keep server coordinates centered while the rider walks. Board empty-handed and walk both ways. Compare tooltips with server values while dragging controls.
- Check aisle height and seating height separately on [double-deck cars](../../../src/korean_trains_immersive_railroading/vehicles/itx_cheongchun/README.md). Exclude support posts from seat groups. Narrow the aisle hit area to the cushion if it blocks window seats.

## Editable parts

- Keep repeated parts, coupler references, bogey pivots and controls in code. Use one local OBJ beside its module for hand-edited shapes. Extract only the portion shared by two families and check dependencies with Import Linter.
- [Export from Blender](https://docs.blender.org/manual/en/latest/files/import_export/obj.html) in metres at scale 1, Forward −Z, Up Y, single triangulated object. Disable UVs, normals, materials, groups and colors. Blender (X, −Z, Y) corresponds to IR (X, Y, Z). Set the origin at the part datum.
- This single-color cabinet is illustrative. The caller sets the group, position and atlas color. Existing vehicles do not need the file.

```python
from pathlib import Path
from korean_trains_immersive_railroading.geometry.obj import add_part

cab = mesh.translated((-7.093, 2.853, 0))
cab.group = "CAB_INTERIOR_1"
add_part(cab, "sage", Path(__file__).with_name("cabinet.obj"))
```

Build with `--extra studio`, edit only the OBJ and compare both reviews for unintended group changes. Use this path for static single-material parts without custom UVs.
