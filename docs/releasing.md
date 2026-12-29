# GitHub releases

[Build and test](development.md) · [Workflow](../.github/workflows/pack.yml) · [Player guide](trains.md) · [Player documentation](development.md#player-documentation)

Pull requests, pushes to `main` and manual runs build a test artifact. A pushed `v*` tag matching the [project version](../pyproject.toml) also creates a **draft** release. Only the draft job can write to the repository.

## Check the candidate

1. Update the version and run `uv lock`. Review the diff and run the [tests](development.md#build-and-test). From a clean checkout of the candidate commit, build and verify the full pack.

   ```sh
   out="dist/$(git rev-parse HEAD)"
   file="korean-trains-immersive-railroading-$(uv version --short).zip"
   uv run --locked korean-trains-immersive-railroading build --out "$out"
   uv run --locked korean-trains-immersive-railroading check "$out/$file"
   (cd "$out" && sha256sum -c "$file.sha256")
   ```

2. [Test in game](development.md#in-game) on a fresh client and dedicated server, then on a copy of a previous world. Include assembly, driving, boarding, loading, unloading and a restart.
3. On mobile and desktop, follow both READMEs to their guides and the shared [gallery](gallery/README.md). Check that each gallery page links to the right train. Check the install path, fuel requirements and first drive. Use an in-game image for the [social preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview). Check that the trains are recognizable at thumbnail size.
4. Compare the Actions build for that commit with the local ZIP. Extract the outer `pack-<commit>.zip` once to get the install ZIP and checksum. Keep the inner ZIP compressed. After approval, push the matching version tag for that commit.

## Check the draft

1. Verify the tag, commit and **Draft** status. Attach only the versioned install ZIP. Compare its checksum with the tested build and [GitHub's asset digest](https://github.blog/changelog/2025-06-03-releases-now-expose-digests-for-release-assets/).
2. Edit the English notes for players. Describe what changed, required mods, upgrade steps and known limitations. Check every language link and the publisher, contact and unofficial status on each distribution surface against the [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines).
3. For a stable release, check **Set as the latest release** and clear **Set as a pre-release**. Publish only after final approval.
4. While signed out, follow the [latest release](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases) links in the READMEs, download the ZIP, verify the checksum and install the downloaded copy.

## Recovery

If a build fails, check the tag, lockfile, font hash and vehicle tests. Retry a transient failure only after checking for an existing draft. Stop if the tag moved or the checksums differ. Use a new tag and version for changed source.

To roll back, stop the game and server. Restore the pre-upgrade world backup and the matching mods and pack on both sides.
