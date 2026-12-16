# New repository checklist

Copy this list into the first issue of the new project.

- [ ] **Naming convention**: the public name and the repository name follow [NAMING.md](../NAMING.md)
- [ ] **Repository description**: one or two sentences, the same text as in [products.json](../products.json)
- [ ] **GitHub topics**: `redmine`, `redmine-friendly`, and `redmine-plugin` or `redmine-theme`
- [ ] **README template**: based on one from [templates](../templates), no placeholders left
- [ ] **Product icon**: `assets/icons/<id>.svg` drawn by the [icon rules](iconography.md)
- [ ] **Social preview**: generated, checked by eye and uploaded in the repository settings
- [ ] **Compatibility information**: tested Redmine versions and databases
- [ ] **Installation documentation**: verified steps including migrations, upgrade and uninstallation
- [ ] **License**: a `LICENSE` file chosen for the project
- [ ] **Screenshots**: real product, demo data, see [screenshots](screenshots.md)
- [ ] **Related projects**: required and optional relations to the other products
- [ ] **Organization profile update**: the product is listed in [.github/profile/README.md](https://github.com/redmine-friendly/.github/blob/main/profile/README.md)
- [ ] **Brand compliance check**: `python3 scripts/check-brand.py` reports no errors

## Steps in this repository

1. Draw the icon and save it as `assets/icons/<id>.svg`.
2. Add the product to `products.json`: `id`, `name`, `repo`, `type`, `subtitle`, `description`, `topics`.
3. Run `scripts/generate-previews.py <id>` and look at the PNG. The script shrinks long names and stops when a name does not fit.
4. Add the product to the tables in `README.md`, `NAMING.md` and `docs/iconography.md`.
5. Copy `templates/AGENTS.md` and `templates/CLAUDE.md` to the new repository.
6. Run the check.
