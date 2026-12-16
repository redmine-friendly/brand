#!/usr/bin/env python3
"""Read-only consistency check of the Redmine Friendly brand.

Usage: python3 scripts/check-brand.py [--offline]

--offline checks only the files in this repository. Without it the script also
reads the GitHub organization through the GitHub CLI (gh). Nothing is changed.
Exit code: 0 no errors, 1 errors found.
"""
import json
import re
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOOTER = "Part of the [Redmine Friendly](https://github.com/redmine-friendly) ecosystem."
RAW = "https://raw.githubusercontent.com/redmine-friendly/brand/main/"
PNG_SIZES = {
    "assets/logos/logo-light.png": (615, 100),
    "assets/logos/logo-dark.png": (615, 100),
    "assets/avatars/github-avatar.png": (512, 512),
    "assets/favicons/favicon-16.png": (16, 16),
    "assets/favicons/favicon-32.png": (32, 32),
    "assets/favicons/favicon-64.png": (64, 64),
    "assets/favicons/apple-touch-icon.png": (180, 180),
}
SVGS = ["assets/logos/logo-light.svg", "assets/logos/logo-dark.svg", "assets/symbols/mark.svg",
        "assets/symbols/mark-dark.svg", "assets/avatars/avatar.svg", "assets/favicons/favicon.svg",
        "assets/previews/palette.svg"]
errors, warnings = [], []


def check(ok, message):
    if not ok:
        errors.append(message)
    return ok


def svg_root(path):
    if not check((ROOT / path).exists(), f"{path}: missing"):
        return None
    try:
        return ET.parse(ROOT / path).getroot()
    except ET.ParseError as error:
        errors.append(f"{path}: invalid SVG ({error})")
        return None


def check_png(path, size):
    if check((ROOT / path).exists(), f"{path}: missing"):
        head = (ROOT / path).read_bytes()[:24]
        check(head[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", head[16:24]) == size,
              f"{path}: not a PNG of {size[0]} x {size[1]} px")


def check_icon(path):
    root = svg_root(path)
    if root is None:
        return
    text = (ROOT / path).read_text()
    check(root.get("viewBox") == "0 0 24 24", f"{path}: viewBox is not 0 0 24 24")
    for part in ('stroke-width="2"', 'stroke-linecap="round"', 'stroke-linejoin="round"'):
        check(part in text, f"{path}: missing {part}")
    check("Gradient" not in text and "filter" not in text, f"{path}: gradients and filters are not allowed")


def check_files(products):
    for path in SVGS:
        svg_root(path)
    for path, size in PNG_SIZES.items():
        check_png(path, size)
    readme = (ROOT / "README.md").read_text()
    for product in products:
        pid = product["id"]
        check_icon(f"assets/icons/{pid}.svg")
        check_icon(f"assets/icons/{pid}-dark.svg")
        check_png(f"assets/previews/{pid}.png", (1280, 640))
        root = svg_root(f"assets/previews/{pid}.svg")
        if root is not None:
            title = root.findtext("{http://www.w3.org/2000/svg}title")
            check(title == f"Redmine Friendly {product['name']}", f"assets/previews/{pid}.svg: outdated name, run the generator")
        check(product["repo"] in readme, f"README.md: {pid} is not listed")

    tokens = json.loads((ROOT / "tokens/colors.json").read_text())["color"]
    css = (ROOT / "tokens/brand.css").read_text()
    for name, token in tokens.items():
        check(f"--rf-brand-{name}: {token['$value']};" in css, f"tokens/brand.css: --rf-brand-{name} differs from colors.json")

    for page in ROOT.rglob("*.md"):
        if {".venv", "templates"} & set(page.relative_to(ROOT).parts):
            continue
        text = re.sub(r"```.*?```", "", page.read_text(), flags=re.S)
        for link in re.findall(r"\]\(([^)\s]+)\)|(?:src|srcset)=\"([^\"]+)\"", text):
            target = (link[0] or link[1]).split("#")[0]
            if target and not re.match(r"[a-z]+:", target):
                check((page.parent / target).exists(), f"{page.relative_to(ROOT)}: broken link {target}")


def gh(*args):
    result = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
    return result.stdout if result.returncode == 0 else None


def fetch(org, repo, path):
    return gh(f"repos/{org}/{repo}/contents/{path}", "-H", "Accept: application/vnd.github.raw")


def check_readme(repo, name, text):
    check(re.search(rf"^# Redmine Friendly {re.escape(name)}$", text, re.M), f"{repo}: README heading is not 'Redmine Friendly {name}'")
    check(RAW + "assets/logos/logo-light.svg" in text and RAW + "assets/logos/logo-dark.svg" in text,
          f"{repo}: README has no shared logo for light and dark mode")
    check(FOOTER in text, f"{repo}: README has no shared footer")
    check("{{" not in text, f"{repo}: README contains a placeholder")
    if not re.search(r"!\[[^\]]*\]\((?!https://img\.shields\.io)[^)]+\.(?:png|jpe?g|gif|webp)", text):
        warnings.append(f"{repo}: README has no screenshot")


def check_organization(data):
    org = data["organization"]
    listing = gh("--paginate", f"orgs/{org}/repos?type=public&per_page=100",
                 "--jq", ".[] | {name, description, topics, archived} | @json")
    if listing is None:
        errors.append("cannot read the organization, run 'gh auth status' or use --offline")
        return
    repos = {r["name"]: r for r in map(json.loads, listing.splitlines())}
    known = {p["repo"] for p in data["products"]} | set(data["not_products"])
    for name, repo in repos.items():
        check(repo["archived"] or name in known, f"{name}: public repository is not in products.json")

    profile = fetch(org, ".github", "profile/README.md") or ""
    check(profile, ".github: profile/README.md is missing")
    for product in data["products"]:
        name = product["repo"]
        if not check(name in repos, f"{name}: not a public repository of {org}"):
            continue
        repo = repos[name]
        check(repo["description"] == product["description"], f"{name}: description differs from products.json")
        missing = set(product["topics"]) - set(repo["topics"])
        check(not missing, f"{name}: missing topics {', '.join(sorted(missing))}")
        check(f"github.com/{org}/{name})" in profile, f"{name}: not linked from the organization profile")
        check(f"assets/icons/{product['id']}.svg" in profile, f"{name}: no icon in the organization profile")
        check_readme(name, product["name"], fetch(org, name, "README.md") or "")
        check("redmine-friendly/brand" in (fetch(org, name, "AGENTS.md") or ""), f"{name}: AGENTS.md does not refer to the brand repository")
        query = f'{{repository(owner:"{org}",name:"{name}"){{usesCustomOpenGraphImage}}}}'
        if gh("graphql", "-f", f"query={query}", "--jq", ".data.repository.usesCustomOpenGraphImage") != "true\n":
            warnings.append(f"{name}: social preview is not uploaded (assets/previews/{product['id']}.png)")


def main():
    args = sys.argv[1:]
    if set(args) - {"--offline"}:
        sys.exit(__doc__)
    data = json.loads((ROOT / "products.json").read_text())
    check_files(data["products"])
    if not args:
        check_organization(data)
    for message in errors:
        print(f"ERROR    {message}")
    for message in warnings:
        print(f"WARNING  {message}")
    print(f"{len(data['products'])} products, {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
