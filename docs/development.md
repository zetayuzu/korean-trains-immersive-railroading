# Build and test

[Installation](../README.md) · [Player guide](trains.md) · [Release guide](releasing.md)

From the repository root, use [uv](https://docs.astral.sh/uv/) with Python 3.11 or newer. Download [Nanum Gothic Bold](https://github.com/google/fonts/tree/main/ofl/nanumgothic) once for gauges and signs. The builder verifies the font hash.

```sh
version=$(uv version --short)
mkdir -p .cache
curl -fsSL https://raw.githubusercontent.com/google/fonts/245b697e303885b8b8373d75459623eee23259fb/ofl/nanumgothic/NanumGothic-Bold.ttf -o .cache/KR.ttf
uv run --locked korean-trains-immersive-railroading list
uv run --locked korean-trains-immersive-railroading build
uv run --locked korean-trains-immersive-railroading check dist/korean-trains-immersive-railroading-${version}.zip
(cd dist && sha256sum -c korean-trains-immersive-railroading-${version}.zip.sha256)
```

The [fleet](../src/korean_trains_immersive_railroading/fleet.py) lists vehicle IDs and families. For a quick check, pass the same `--only` value to `build` and `check`. Use a family such as `ktx1` for checks that span multiple cars.

```sh
uv run --locked korean-trains-immersive-railroading build --only kr_youth_4 --out .cache
uv run --locked korean-trains-immersive-railroading check --only kr_youth_4 .cache/korean-trains-immersive-railroading-${version}-kr_youth_4.zip
uv run --locked korean-trains-immersive-railroading build --only ktx1 --out .cache
uv run --locked ruff check
uv run --locked ruff format --check
uv run --locked lint-imports
uv run --locked --extra studio ty check
uv run --locked --extra studio pytest -q
uv run --locked --group docs lychee --offline --include-fragments=anchor-only --extensions md ./*.md docs src .agents
```

Run the full suite before submitting. [Lychee](https://lychee.cli.rs/) checks local files and section links in Markdown. Check external links separately.

The [workflow](../.github/workflows/pack.yml) pins the Python and uv versions for release builds. When editing it, run [actionlint](https://github.com/rhysd/actionlint) and [zizmor](https://docs.zizmor.sh/) locally.

```sh
actionlint .github/workflows/pack.yml
zizmor --offline .github/workflows/pack.yml
```

### Regression tests

Run a focused suite with `uv run --locked --extra studio pytest tests/vehicles`. Choose the smallest test that reproduces the failure.

- `tests/geometry` checks reusable mesh, texture and import operations.
- `tests/vehicles` checks seating, clearances, markings and loads against the vehicle references. Measure the resulting surfaces when the shape matters.
- `tests/pack` checks saved IDs and the install format. Keep the published stock index as a compatibility baseline. Start with a valid ZIP and change one field when testing rejection.
- `tests/test_player_docs.py` follows each train from both guides to its gallery and checks which photo opens at full size. Check layout and image quality in the rendered pages.

The full build checks every exported vehicle with the production font. Verify driving and loading in game.

## Editing a vehicle

In a [vehicle layout](../src/korean_trains_immersive_railroading/vehicles/ktx_eum/layout.py), store mass in kilograms. Dimensions are in metres. The [multiple-unit helpers](../src/korean_trains_immersive_railroading/ir/multiple_unit.py) convert aisle bounds from the front of the car and set shared diesel controls. Keep floor height, pivot placement, coupler offsets and slack with the vehicle. Check the exported weight against the layout and the consist total against the prototype or the documented design.

Each [family](../src/korean_trains_immersive_railroading/vehicles) owns its layout, livery, assembly and checks. Put reusable components in [parts](../src/korean_trains_immersive_railroading/parts). Import Linter checks that families stay independent.

The [voxel grid](../src/korean_trains_immersive_railroading/geometry/voxel.py) culls hidden faces. [Raised lettering](../src/korean_trains_immersive_railroading/parts/markings.py) uses one glyph grid across the nose and both sides. Limit depth to prevent overlapping strokes at oblique angles. Define bogie pivots, axles and controls per vehicle. Follow the [7315 review procedure](../src/korean_trains_immersive_railroading/vehicles/dl7315/README.md#editing-the-model) and recheck assembly costs after changes to part bounds.

<a id="in-game"></a>

## Standalone installation and save compatibility

Use the [tested game and mod versions](../README.md#installation). Start with fresh settings on both sides. Use the same install ZIP in each instance and compare hashes. Test without a modpack or custom recipes.

| Check | What to verify |
| --- | --- |
| Installation | Join with IR, Track API and Universal Mod Core. Match the available vehicles to the fleet. An empty tank should prevent powered movement. |
| Driving | Add a compatible fuel source. On IE biodiesel, start and brake 7315 with wagons and each multiple-unit set. Check both cabs, a grade and a curve. |
| Assembly and boarding | Assemble from the frame in Survival. Verify component consumption, enter cabs and coaches and sit by an upper-deck window in ITX-Cheongchun car 4. |
| Freight | Load and unload solids and fluids. Check the visible load at each inventory threshold. |
| Restart | Save after coupling and after driving. Rejoin and compare UUIDs, positions, couplings, fuel and cargo. Move the train at low speed and check that every car follows. |

The [depot](gallery/README.md) and [lineup](gallery/images/lineup.webp) show parked vehicles on standard gauge. For the README lineup, use six parallel tracks spaced six blocks apart, center to center. Face the trains from the center of the yard with a 47° field of view. Keep the shed and both rows of lights in the frame.

Record supplied parts, fuel, commands and testing tools with the run results. Repeat the join without test tools. Board the train in game to check passenger views. Select a seat where available. In coaches with decorative seats, check the view while walking along the aisle.

To compare rendering costs, hold the client, world, camera, resolution, render distance and settings fixed. Record the empty track, one six-car KTX-Eum and three parallel sets. Separate loading from steady frame times. Record whether engines are running and cars are coupled. Treat timings on a software renderer as specific to that machine.

### Existing worlds

Stop the server, back up the world and test the upgrade and rollback on separate copies. Compare vehicle IDs, components, positions, rotations, coupler pairs, inventories and fluids. Test single-player and multiplayer separately. If single-player prompts for an experimental-settings backup, make one before continuing.

One connection to a 40-car world with UMC 1.3.1 crashed the client. A null `mapper` in `TagSerializer.init` preceded `Definition null`. Retries on the same backup and tests on [1.3.2](https://modrinth.com/mod/universal-mod-core/version/gDsS2vdR) did not reproduce it. The cause and fix remain unconfirmed.

Preserve the original world if joins keep failing. Compare the client and server mod versions and pack hashes, capture matching log excerpts and follow [recovery](releasing.md#recovery).

## Geometry sources

Generate repeated geometry and IR groups in Python. Pillow is the only runtime dependency for building the fleet. Use the [part importer](../src/korean_trains_immersive_railroading/geometry/obj.py) for hand-edited geometry. Keep the source with its vehicle or shared module. Include only the assembled model in the pack. Follow [editable parts](../.agents/skills/author-ir-stock/SKILL.md#editable-parts) and build with `uv run --locked --extra studio korean-trains-immersive-railroading build` for those parts.

Use an editable install during development. A stale wheel can hide source changes. To check packaging, run `uv build --wheel`, install the wheel in a clean environment and rebuild outside the checkout with the same font. Compare ZIP hashes.

## Inspect the pack in Blender

CI exports every vehicle from the checked ZIP and validates the GLBs before uploading the pack. To reproduce this step locally, use Node.js and npm.

```sh
npm ci --ignore-scripts --no-audit
version=$(uv version --short)
out=.cache/${version}
uv run --locked --extra studio korean-trains-immersive-railroading review dist/korean-trains-immersive-railroading-${version}.zip "$out"
npm run inspect -- "$out"
```

For optional Blender scenes and sightline checks, replace the review and inspect commands with the following. uv provisions bpy 5.3.1 for Python 3.13 separately. Allow space for the download and renders. No Blender desktop or persistent server is needed. Open the repository root to use the [agent instructions](../AGENTS.md) and local skills. A single-vehicle ZIP limits the work to that vehicle.

```sh
npm run studio -- dist/korean-trains-immersive-railroading-${version}.zip "$out"
```

Use a fresh output path. Rerunning replaces generated scenes. Save manual work separately.

- `fleet.json` records pack, GLB and texture hashes, triangle counts, bounds and bogie pivots. [Trimesh](https://trimesh.org/trimesh.exchange.obj.html) reads the GLB back to compare vertices, faces, UVs and pixels. The [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) reports format issues in each `*.validation.json` file.
- Each vehicle gets a textured Blender scene, six PNG views and a front bogie view in `gear/`. Rotate `PIVOT_FRONT` or `PIVOT_REAR` about Z to check clearance. Wheels follow the bogie. Test individual motion, glazing and lights in IR.
- For 7315 check two brake labels from three driver positions. For KTX-I and ITX-Saemaeul check instruments, handles and windshield from both sides of the desk. Choose relevant sightlines before adding tests to a new car.

Isolate groups to investigate reflections or obstruction. The 7° rotation below illustrates clearance. It leaves the source ZIP unchanged.

```sh
uv run studio.py "$out/kr_dl7315.glb" "$out/cab" --views angle front --only 'CAB_*' '*BRAKE*'
uv run studio.py "$out/kr_dl7315.glb" "$out/curve" --views roof angle --only 'BOGEY_*' FRAME_1 --yaw 7
npm run inspect -- "$out"
```

To compare revisions, run `uv run --locked --extra studio korean-trains-immersive-railroading review <old.zip> .cache/before` and `npm run inspect -- "$out" .cache/before`. Compare paint, definition fields including pivots and group vertices, faces and UVs. Even reordered vertices count. A handrail change on 7315 affected only `FRAME_1` without changing its triangle count. Check physics in game.

Check [IR group names](https://teamopenindustry.gitlab.io/IRWiki/reference/models/resourcepacks.html) after OBJ export. Compare silhouettes and liveries at platform distance with [Voxel Trains](https://www.curseforge.com/minecraft/texture-packs/voxel-trains-ir) and [Korea Voxel](https://www.curseforge.com/minecraft/texture-packs/korea-voxel-train-pack/files/6618846).

<a id="yard"></a>

## Platform and factory views

[yard](../src/korean_trains_immersive_railroading/yard.py) prints commands and coordinates. Its `backdrop` commands replace blocks. **Use only in a disposable flat test world.** Tested with Minecraft 1.21.1, Create 6.0.10 and IE 12.4.2-194. Create is only needed for this backdrop.

1. Lay straight standard-gauge track at X=0, Y=−58 from Z=−80 to 22. Extend behind longer trains. Review the generated commands before running them in the test console. They build the platform, shed wall, steel scaffolding and gears. Set clear weather and time 3000.
2. Point the front toward +Z. Supply front coupler X, vehicle Y and front coupler Z. Each `views` line contains a name, spectator feet X Y Z, yaw and pitch. The five numbers work with `tp`.
3. Use 70° FOV and 1600×1000. Nose and platform target the front, badge and axle target the forward coach section, and board and reverse target the center of a 23.50 m coach. Offset the Saemaeul board 0.98 m toward +Z. Board in game to check passenger views.

```sh
uv run --locked korean-trains-immersive-railroading yard backdrop
uv run --locked korean-trains-immersive-railroading yard views --front 0.5 -57.6317 16
```

## Gallery photos

In `docs/gallery/`, keep each page’s photos in a matching folder. For example, `ktx-i.md` uses `images/ktx-i/front.webp` and `freight.md` uses the displayed car number in `images/freight/40026-side.webp`. Keep fleet overviews directly in `images/`. Link to the same file wherever a photo appears.

Before changing a model, open its gallery from the README and note which views show the parts you plan to change. After the final build, compare each of those views with the vehicle in game. Replace outdated images in the same change as the remodel. Reuse image paths where the subjects match so thumbnails and links stay current.

Use the same track, light and field of view for [vehicle comparisons](gallery/README.md). Hide the HUD. Start with the full side, both ends and the front bogie. Photograph the cab and passenger compartment where present. Compare cargo levels without moving the camera. Keep the ZIP hash, camera positions and unselected captures outside Git.

Inspect the empty scene first. Check the server log for failed commands and verify that each light and wire has a support. After landscaping, trace both rails through tunnel entrances and check the riverbanks. With the train in place, check the view through the cab and passenger windows.

Select only our own in-game photos. Check the edges of each original and preview the crops at README, gallery and comparison-table widths. Retake views with obstructions, unfinished scenery or on-screen prompts. Check for private information, strip metadata and link each WebP to the full image. Use the in-game name and familiar railway terms. Record the Minecraft, IR and pack versions for the shots.

Before committing, check the gallery files in the diff. Follow both READMEs, the gallery index and both player guides to the vehicle page on narrow and wide screens. Open each original and check the return links. If a visible change has no updated photo, explain which views still apply or flag the missing shot.

## Player documentation

Edit the [README](../README.md) and [guide](trains.md) alongside their Korean versions ([README](../README.ko.md), [guide](trains.ko.md)). Check search terms in Creative and keep the same section IDs in both guides.

Both languages share the [English gallery](gallery/README.md). When adding a train, link its page from the gallery index, both READMEs and both guides. Link back to the train’s section in the English guide.
