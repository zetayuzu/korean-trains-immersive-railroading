---
name: review-ir-stock
description: Review IR vehicle packs, geometry changes, textures, visibility, behavior in game and persistence across reconnects.
---

# Review rolling stock

Run the [build and studio commands](../../../docs/development.md) at the repository root. Keep separate review directories. Match each `fleet.json` archive hash to its ZIP. For partial builds, pass the same `--only` to `check`. For different versions, run the current `review` on each, then `npm run inspect -- <candidate> <baseline>`. Separate definition, texture and group changes. Aim for identical output on refactors and account separately for version and label changes.

1. Follow `stock.json` to each definition, OBJ, MTL and PNG. Preserve directories since textures share a filename. Trace Khronos errors through conversion and examine warnings. Group `bounds_m` uses OBJ coordinates in metres.
2. Open front, both sides, roof, back and oblique views. Confirm camera alignment since auto-fit scales with body length. Check lettering on both sides, railing ends, wheel contact, window and seat pitch and car ends.
3. Locate the cause before editing. For a floating rail check contact between both post ranges and the top bar. Isolate `--only 'BOGEY_FRONT*'`, add the frame and turn with `--yaw`. Blender uses (X, −Z, Y). Recheck static poses on actual IR curves.
4. Test physics and views with the same ZIP on both sides of a fresh isolated world. Record consumption from frame through plates even with supplied parts. Verify track segments before moving as floating cars can count toward a consist. Test [upgrade and restore](../../../docs/development.md#in-game) separately in a copy of a previous world. Compare front and rear neighbors and cargo slots. Join without test tools too.
5. Board cabs and coaches empty-handed. Verify tooltips, dragging and actual effects separately. Warm up and test slow reverse coupling, forward motion, grades, curves, braking, normal client and server shutdown and rejoin. Check IDs, UUIDs, couplings, fuel and restart. Record commands and manual interventions.
6. Compare actual player views and equivalent creator packs before judging. Separate in-game defects, preview artifacts and taste. When practical, establish a failing regression test on the prior version. Repeat the scene after fixing.
7. Review the [public gallery](../../../docs/development.md#gallery-photos) against the finished ZIP. Match each visible change to its published views, including thumbnails. Inspect the proposed diff for missing or stale images and confirm the capture versions. Keep comparison exports and third-party shots private.

## Compare materials and shapes

Use the [shared camera and scene](../../../docs/development.md#yard). Label baseline, candidate and comparable third-party stock. Retake incomplete frames after moving. Select by distant and platform views first. Inspect close-ups next. Match lighting at night.

Check platform details against close-ups, elevations or orthographic views and in-game examples. Distinguish passenger doors, cabin windows, crew doors and side windows. Trace panel and glass outlines, both edges of the window stripe, markings and seams independently. Check interior occlusion from both diagonals. Record train-specific evidence and estimates separately when sources disagree. Compare against real details missing from other packs too.

For a lofted shell, inspect the unpainted silhouette and the lit model from both sides. Sweep past the window line in game. IR can draw both sides of a face, so coincident interior and exterior panels may flicker even when an editor looks clean. Compare coupling planes and individual bogie centres with the drawings before checking total length.

UV changes can trigger `mesh changed`. Compare OBJ positions referenced by faces per group before attributing geometry changes. Save after coupling and again after driving. Log each UUID, both end positions, coupling count and fuel. Distinguish warnings before login from actual separation after joining.
