# Iconography

Every product has one icon that shows its function. Products differ by icon and name, never by colour or by a logo of their own.

| Icon | Product | Meaning |
|:---:|---|---|
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/icons/theme-dark.svg"><img alt="" src="../assets/icons/theme.svg" width="32"></picture> | Theme | Page layout with a sidebar |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/icons/support-dark.svg"><img alt="" src="../assets/icons/support.svg" width="32"></picture> | Support | List with the issue drawer |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/icons/checklists-dark.svg"><img alt="" src="../assets/icons/checklists.svg" width="32"></picture> | Checklists | Ticked items |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/icons/my-work-dark.svg"><img alt="" src="../assets/icons/my-work.svg" width="32"></picture> | My Work | A person and their own work |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/icons/recurring-tasks-dark.svg"><img alt="" src="../assets/icons/recurring-tasks.svg" width="32"></picture> | Recurring Tasks | Repeating loop |

## Drawing a new icon

- `viewBox="0 0 24 24"`, `stroke-width="2"`, `stroke-linecap="round"`, `stroke-linejoin="round"`, no fill
- One colour, Navy `#142B49`. The generator makes the white version for dark surfaces.
- Keep strokes within 2 to 22 of the grid, so that icons have the same optical size. Leave at least 2 units between strokes.
- Use simple geometry that is readable at 16 px. No gradients, shadows, text or emoji.
- Add a `<title>` with the product name.

Save the file as `assets/icons/<id>.svg`, where `<id>` matches `products.json`. Always show the product name next to the icon.
