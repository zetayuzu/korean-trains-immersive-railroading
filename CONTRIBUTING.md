# Contributing to Korean Trains Immersive Railroading

[Player guide](docs/trains.md) · [Editing player docs](docs/development.md#player-documentation)

## Report a problem

Search [existing issues](https://github.com/zetayuzu/korean-trains-immersive-railroading/issues) before [reporting a bug](https://github.com/zetayuzu/korean-trains-immersive-railroading/issues/new?template=bug.yml). If you find a match, add your reproduction steps there. For a detail that differs from a real train, include the set number or year and a link to the relevant photo or drawing. Door shapes and seating layouts can vary within a class.

## Propose a change

1. Check the [vehicle notes](src/korean_trains_immersive_railroading/vehicles) and [MIT license](LICENSE). If you propose third-party assets, include the source, required attribution and evidence that the project can distribute them under MIT.
2. Keep the change focused. Keep maintenance documentation in English. Update the affected player guides together and check links and rendering in each language.
3. For code changes, [build and test](docs/development.md#build-and-test) the affected vehicles. Check all families that share a changed part.
4. Explain the change and verification in your PR. Include matching camera views for visual changes and results from a copy of an older world for save changes. Mention anything that still needs in-game testing.

Keep install ZIPs, game files, worlds and logs out of commits. Remove personal information and server addresses before posting in public.
