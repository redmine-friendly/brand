# Colors

![Redmine Friendly palette](../assets/previews/palette.svg)

| Token | Value | Role |
|---|---|---|
| Navy | `#142B49` | Symbol, text on light surfaces, dark background |
| Coral | `#FF6058` | Smile and decorative accent |
| Deep Coral | `#C93630` | Links and primary buttons on light surfaces |
| Coral Hover | `#A12722` | Hover state on light surfaces |
| Coral Light | `#FFC0BC` | Links and secondary text on navy |
| Slate | `#52647A` | Secondary text on light surfaces |
| Cloud | `#F2F5F9` | Soft surface |
| White | `#FFFFFF` | Surface, text on navy |

## Contrast

WCAG AA asks for at least 4.5:1 for normal text.

| Text | Surface | Ratio | Normal text |
|---|---|---|---|
| Navy | White | 14.3:1 | yes |
| Navy | Cloud | 13.1:1 | yes |
| Deep Coral | White | 5.2:1 | yes |
| Deep Coral | Cloud | 4.7:1 | yes |
| Coral Hover | White | 7.4:1 | yes |
| Slate | White | 6.1:1 | yes |
| Slate | Cloud | 5.6:1 | yes |
| Coral Light | Navy | 9.2:1 | yes |
| White | Navy | 14.3:1 | yes |
| Coral | White | 3.0:1 | **no**, graphics only |

## Files

- [tokens/colors.json](../tokens/colors.json): values for tools, in the Design Tokens format
- [tokens/brand.css](../tokens/brand.css): CSS custom properties with the `--rf-brand-` prefix

These colours are for GitHub, documentation and a website. The Redmine theme keeps its own `--rf-*` palette.
