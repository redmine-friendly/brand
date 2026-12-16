# Logo usage

## Variants

| Surface | Horizontal logo | Symbol |
|---|---|---|
| White, light | [logo-light.svg](../assets/logos/logo-light.svg) | [mark.svg](../assets/symbols/mark.svg) |
| Navy, dark | [logo-dark.svg](../assets/logos/logo-dark.svg) | [mark-dark.svg](../assets/symbols/mark-dark.svg) |

Prefer SVG. The wordmark is converted to outlines, so it needs no font.

## Space and size

- Keep clear space of at least a quarter of the symbol height on all sides.
- Below 160 px of width use the symbol alone.
- For favicons use the prepared [files](../assets/favicons).

The terms for using the logo are in [LICENSE.md](../LICENSE.md#brand-assets).

## Do not

- stretch, rotate or redraw the logo
- change its colours, or add shadows, gradients or other letters
- combine it with the name or icon of a product into a new logo
- place it on working screens of Redmine

## In a README

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/redmine-friendly/brand/main/assets/logos/logo-dark.svg">
  <img alt="Redmine Friendly" src="https://raw.githubusercontent.com/redmine-friendly/brand/main/assets/logos/logo-light.svg" width="260">
</picture>
```

Viewers without support for dark mode show the light version.
