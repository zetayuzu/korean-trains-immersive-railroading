// Khronos validator runs locally. Never resolve external assets from a GLB.
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import { isDeepStrictEqual } from "node:util";
import { join } from "node:path";
import { validateBytes } from "gltf-validator";

const studio = process.argv[2] === "--studio";
const dir = process.argv[studio ? 4 : 2] ?? ".cache/review";
const run = (...args) => execFileSync("uv", ["run", ...args], { stdio: "inherit" });
if (studio) {
  if (!process.argv[3]) throw new Error("Supply an IR ZIP path");
  run("--locked", "--extra", "studio", "korean-trains-immersive-railroading", "review", process.argv[3], dir);
}
async function fleet(folder) {
  return JSON.parse(await readFile(join(folder, "fleet.json"), "utf8")).vehicles;
}

const vehicles = await fleet(dir);
const baseline = !studio && process.argv[3] ? await fleet(process.argv[3]) : null;
if (baseline) {
  for (const id of new Set([...Object.keys(baseline), ...Object.keys(vehicles)])) {
    const prev = baseline[id];
    const curr = vehicles[id];
    if (!prev || !curr) {
      console.log(id, prev ? "removed" : "added");
      continue;
    }
    if (prev.atlas_sha256 !== curr.atlas_sha256) console.log(id, "atlas changed");
    if (!prev.definition || !curr.definition) throw new Error("Rebuild both manifests with IR definitions");
    for (const field of new Set([...Object.keys(prev.definition), ...Object.keys(curr.definition)])) {
      if (!isDeepStrictEqual(prev.definition[field], curr.definition[field])) console.log(id, field, "changed");
    }
    for (const group of new Set([...Object.keys(prev.groups), ...Object.keys(curr.groups)])) {
      const before = prev.groups[group]?.mesh_sha256;
      const after = curr.groups[group]?.mesh_sha256;
      if ((prev.groups[group] && !before) || (curr.groups[group] && !after))
        throw new Error("Rebuild both manifests with mesh hashes");
      if (before !== after) console.log(id, group, !before ? "added" : !after ? "removed" : "mesh changed");
    }
  }
}
for (const [id, vehicle] of Object.entries(vehicles)) {
  if (!/^[a-z0-9_-]+$/.test(id)) throw new Error("Invalid vehicle ID");
  const file = id + ".glb";
  const data = await readFile(join(dir, file));
  if (createHash("sha256").update(data).digest("hex") !== vehicle.glb_sha256)
    throw new Error("Stale review file " + file);
  const report = await validateBytes(data, { uri: file, writeTimestamp: false });
  const { numErrors, numWarnings } = report.issues;
  console.log(file, numErrors, "errors,", numWarnings, "warnings");
  await writeFile(join(dir, id + ".validation.json"), JSON.stringify(report, null, 2));
  if (numErrors) process.exitCode = 1;
}
if (studio && !process.exitCode) {
  for (const id of Object.keys(vehicles)) {
    const glb = join(dir, id + ".glb");
    const out = join(dir, id);
    run("studio.py", glb, out);
    run("studio.py", glb, join(out, "gear"), "--views", "angle", "left", "--only", "BOGEY_FRONT*");
    if (id === "kr_dl7315") run("src/korean_trains_immersive_railroading/vehicles/dl7315/check_view.py", glb);
    if (["kr_ktx1_pc", "kr_itx_1", "kr_itx_6"].includes(id)) run("src/korean_trains_immersive_railroading/vehicles/ktx1/check_view.py", glb);
  }
}
