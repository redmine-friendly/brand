# Typography

| Use | Font | Fallback |
|---|---|---|
| Interface, website, documentation | Figtree 400, 600, 700 | `system-ui, sans-serif` |
| Code | `ui-monospace` | `monospace` |
| Wordmark and social previews | Inter Bold, converted to outlines | none needed |

- 400 is for text, 600 for emphasis and controls, 700 for headings.
- Never set the wordmark in a live font. Use the supplied [logo files](../assets/logos).
- `tokens/brand.css` names Figtree but does not load it. The [theme](https://github.com/redmine-friendly/redmine_friendly_theme/tree/main/fonts) contains the font files with their SIL Open Font License; copy the license along with the fonts.
- Load fonts from the same site, not from a third-party service.
