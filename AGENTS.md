# Instructions for AI assistants

This repository is the single source of truth for the Redmine Friendly brand. Other repositories link to its files on `main`.

## Before you start

- Read [BRAND.md](BRAND.md) and the document for the area you are changing.
- Public content is in English. Code, scripts and configuration are ASCII only.

## Rules

- Never change the geometry of the files in `assets/logos`, `assets/symbols`, `assets/avatars` and `assets/favicons`. Do not create logo variants, gradients or shadows.
- Do not move or rename assets: raw URLs in other repositories would break.
- Do not edit generated files by hand. Edit `products.json`, the icon or `templates/social-preview.svg` and run `scripts/generate-previews.py`.
- `products.json` lists every public product. Repositories that are not products belong to `not_products` with a reason.
- Colours come from `tokens/colors.json`. Keep `tokens/brand.css` in step with it.
- Do not invent versions, features or statistics. Do not change the terms in [LICENSE.md](LICENSE.md) without the owner.
- Do not publish private repositories, internal addresses or customer data, including in screenshots.

## Work in product repositories

- Follow [GITHUB.md](GITHUB.md) and [docs/new-repository.md](docs/new-repository.md).
- Keep the technical content of existing READMEs. Do not replace them with a template.
- A brand change never touches runtime code, versions, licenses or the palette of the Redmine theme.

## Before you finish

Run `python3 scripts/check-brand.py`. It only reads and reports.
