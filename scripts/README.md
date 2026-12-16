# Scripts

## generate-previews.py

Creates the social previews, the dark icons and the palette image from [products.json](../products.json), the icons and [tokens/colors.json](../tokens/colors.json).

```sh
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/generate-previews.py            # everything
.venv/bin/python scripts/generate-previews.py checklists # one product
```

Text is converted to outlines, so the SVG files look the same everywhere. A name that is too long is made smaller down to a set minimum; if it still does not fit, the script stops with an error.

## check-brand.py

Read-only consistency check. It needs Python 3 and, for the online part, a signed-in [GitHub CLI](https://cli.github.com/).

```sh
python3 scripts/check-brand.py            # files and the GitHub organization
python3 scripts/check-brand.py --offline  # files in this repository only
```

It reports:

- missing or malformed logos, icons and previews, and wrong image dimensions
- colours that differ between the JSON and CSS tokens
- broken relative links
- public repositories missing from `products.json`
- product READMEs without the logo, the full name or the shared footer, or with placeholders
- products missing from the organization profile
- descriptions and topics that differ from `products.json`
- warnings for a social preview that is not uploaded and for a README without a screenshot

Errors give exit code 1, warnings do not. The script never changes anything.
