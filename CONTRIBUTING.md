# Contributing

Corrections of the documentation, broken links and the scripts are welcome as issues or pull requests.

Changes to the logo, the palette or the voice affect every repository. Open an issue first and describe the problem the change solves.

By contributing you agree that your contribution is published under the terms in [LICENSE.md](LICENSE.md).

## Adding or changing a product

1. Follow the [new repository checklist](docs/new-repository.md).
2. Edit `products.json` and add the icon to `assets/icons`.
3. Run the generator and the check, see [scripts](scripts/README.md).
4. Look at the generated PNG before you commit it.
5. Record the change in [CHANGELOG.md](CHANGELOG.md).

Generated files (`assets/previews/<id>.*`, `assets/previews/palette.svg`, `assets/icons/*-dark.svg`) are committed so that other repositories can link to them. Do not edit them by hand.

Other repositories link to files on the `main` branch. Do not move or rename an asset without updating those links.
