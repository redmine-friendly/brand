<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logos/logo-dark.svg">
  <img alt="Redmine Friendly" src="assets/logos/logo-light.svg" width="360">
</picture>

# Redmine Friendly Brand

Brand guidelines, logos, icons and shared visual assets for the [Redmine Friendly](https://github.com/redmine-friendly) ecosystem: independent open-source themes and plugins that make everyday work in Redmine easier.

This repository is the single source of truth for how the project looks and how it is described. The current version is **Brand 1.0 (A1)**.

![Redmine Friendly logo on white and navy, with the Theme, Support and Checklists icons](assets/previews/brand-overview.png)

## Guidelines

| Document | What it covers |
|---|---|
| [BRAND.md](BRAND.md) | Positioning, voice and the core rules on one page |
| [NAMING.md](NAMING.md) | Product names and repository names |
| [GITHUB.md](GITHUB.md) | Organization profile, READMEs, repository metadata, releases |
| [Logo usage](docs/logo-usage.md) | Variants, clear space, minimum size |
| [Colors](docs/colors.md) | Palette, roles and contrast |
| [Typography](docs/typography.md) | Fonts and weights |
| [Iconography](docs/iconography.md) | How to draw a product icon |
| [Screenshots](docs/screenshots.md) | What a screenshot should show |
| [Website](docs/website.md) | Using the assets on a future website or documentation |
| [New repository](docs/new-repository.md) | Checklist for adding a project |

## Logo

| Variant | Use on | Files |
|---|---|---|
| Horizontal logo, light | White and light surfaces | [SVG](assets/logos/logo-light.svg) · [PNG](assets/logos/logo-light.png) |
| Horizontal logo, dark | Navy and dark surfaces | [SVG](assets/logos/logo-dark.svg) · [PNG](assets/logos/logo-dark.png) |
| Symbol | White and light surfaces, below 160 px of width | [SVG](assets/symbols/mark.svg) |
| Symbol, dark | Navy and dark surfaces, below 160 px of width | [SVG](assets/symbols/mark-dark.svg) |
| Avatar | Organization and social profiles | [SVG](assets/avatars/avatar.svg) · [PNG 512 px](assets/avatars/github-avatar.png) |
| Favicon | Websites | [SVG](assets/favicons/favicon.svg) · [16 px](assets/favicons/favicon-16.png) · [32 px](assets/favicons/favicon-32.png) · [64 px](assets/favicons/favicon-64.png) · [Apple touch icon](assets/favicons/apple-touch-icon.png) |

## Colors

![Palette: Navy #142B49, Coral #FF6058, Deep Coral #C93630, Coral Hover #A12722, Coral Light #FFC0BC, Slate #52647A, Cloud #F2F5F9, White #FFFFFF](assets/previews/palette.svg)

Available as [design tokens in JSON](tokens/colors.json) and as [CSS custom properties](tokens/brand.css) with the `--rf-brand-` prefix.

## Product icons and social previews

| Icon | Product | Icon files | Social preview |
|:---:|---|---|---|
| <picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/theme-dark.svg"><img alt="" src="assets/icons/theme.svg" width="24"></picture> | [Theme](https://github.com/redmine-friendly/redmine_friendly_theme) | [light](assets/icons/theme.svg) · [dark](assets/icons/theme-dark.svg) | [PNG](assets/previews/theme.png) · [SVG](assets/previews/theme.svg) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/support-dark.svg"><img alt="" src="assets/icons/support.svg" width="24"></picture> | [Support](https://github.com/redmine-friendly/redmine_friendly_support) | [light](assets/icons/support.svg) · [dark](assets/icons/support-dark.svg) | [PNG](assets/previews/support.png) · [SVG](assets/previews/support.svg) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/checklists-dark.svg"><img alt="" src="assets/icons/checklists.svg" width="24"></picture> | [Checklists](https://github.com/redmine-friendly/redmine_friendly_checklists) | [light](assets/icons/checklists.svg) · [dark](assets/icons/checklists-dark.svg) | [PNG](assets/previews/checklists.png) · [SVG](assets/previews/checklists.svg) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/my-work-dark.svg"><img alt="" src="assets/icons/my-work.svg" width="24"></picture> | [My Work](https://github.com/redmine-friendly/redmine_friendly_my_work) | [light](assets/icons/my-work.svg) · [dark](assets/icons/my-work-dark.svg) | [PNG](assets/previews/my-work.png) · [SVG](assets/previews/my-work.svg) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/recurring-tasks-dark.svg"><img alt="" src="assets/icons/recurring-tasks.svg" width="24"></picture> | [Recurring Tasks](https://github.com/redmine-friendly/redmine_friendly_recurring_tasks) | [light](assets/icons/recurring-tasks.svg) · [dark](assets/icons/recurring-tasks-dark.svg) | [PNG](assets/previews/recurring-tasks.png) · [SVG](assets/previews/recurring-tasks.svg) |

The product list, the dark icons and the previews come from [products.json](products.json). See [scripts](scripts/README.md) for the generator and the consistency check.

## Using the brand in a project

1. Link to the logo in this repository, do not copy it. The [README templates](templates) contain the snippet with light and dark mode.
2. Use the full product name in headings, for example *Redmine Friendly Checklists*.
3. Use the supplied files as they are. Do not redraw the logo or make a version of it for a single plugin; products differ by their icon.
4. Do not place the logo inside the Redmine interface, and do not present the project as an official part of Redmine.

## License

The logo, icons and previews are **not** under an open-source license: all rights are reserved, but you may use them unmodified to refer to the project. The guidelines and templates are under CC BY 4.0, the scripts, tokens and CSS under MIT. [LICENSE.md](LICENSE.md) has the exact terms.

The licenses of the theme and the plugins cover their code and do not extend to the brand assets.

Redmine Friendly is an independent community project. It is not affiliated with or endorsed by the Redmine project.
