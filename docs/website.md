# Website and documentation

There is no Redmine Friendly website yet and the hosting is undecided. These notes keep the assets ready for one.

## What to reuse

| Need | File |
|---|---|
| Colours in a build tool | [tokens/colors.json](../tokens/colors.json) |
| Colours and base styles | [tokens/brand.css](../tokens/brand.css) |
| Logo for light and dark mode | [assets/logos](../assets/logos) |
| Favicons | [assets/favicons](../assets/favicons) |
| Product icons | [assets/icons](../assets/icons) |

Load `brand.css` after the styles of the site and add the class `rf-docs` to the main content element. It supports the dark scheme of Material for MkDocs (`slate`) and the class `dark` elsewhere. It never loads fonts, see [typography](typography.md).

`brand.css` must not be loaded into Redmine, and the stylesheet of the Redmine theme must not style the website.

## Suggested navigation

- Overview
- Theme
- Support
- Checklists
- My Work
- Recurring Tasks
- Releases

Within each product keep the order Overview, Installation, Usage, Troubleshooting. The front page needs one real screenshot, links to the products and a link to GitHub.

## Keeping it portable

- Write documentation in plain Markdown with relative links, so that it can move between hosts.
- Check the result on a phone and in both colour schemes before publishing.
