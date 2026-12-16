# GitHub standards

## Organization profile

| Setting | Value |
|---|---|
| Display name | Redmine Friendly |
| Description | Open-source themes and plugins for a better everyday experience with Redmine. |
| Avatar | [assets/avatars/github-avatar.png](assets/avatars/github-avatar.png) |

The profile text lives in [redmine-friendly/.github](https://github.com/redmine-friendly/.github). Update it whenever a public product is added, renamed or archived. Infrastructure repositories such as `brand` and `.github` are not listed as products.

Pin the repositories in the order of [products.json](products.json): the theme, its companion plugin, then the standalone plugins.

## README

Start from a template: [plugin](templates/README-plugin.md), [theme](templates/README-theme.md) or [tool](templates/README-tool.md). Adapt the sections to the project and leave out those that would be empty. When you update an existing README, keep all installation steps, warnings and limits.

Order of sections:

1. Redmine Friendly logo, 260 px wide, with light and dark mode
2. Full product name and one sentence on the main benefit
3. Badges: release, supported Redmine version, license, and CI when a workflow exists
4. Screenshot, when one exists
5. Features
6. Requirements
7. Download and installation, activation
8. Configuration and usage
9. Upgrade and uninstallation
10. Known limitations
11. Related projects
12. Contributing
13. License
14. Shared footer

The shared footer:

```markdown
Part of the [Redmine Friendly](https://github.com/redmine-friendly) ecosystem.
```

State only versions that were tested and features that exist.

## Description and topics

The description and topics of every product are kept in [products.json](products.json). A description is one or two short sentences saying what the product does.

Every product has the topics `redmine` and `redmine-friendly`, plus `redmine-theme` or `redmine-plugin`. Add others only when they describe the project.

To apply a change with the GitHub CLI:

```sh
gh repo edit redmine-friendly/REPOSITORY --description "..." --add-topic redmine-friendly
```

## Social preview

Each product has a 1280 × 640 px image in [assets/previews](assets/previews). GitHub offers no API for it, so upload the PNG by hand in **Settings > General > Social preview** of the repository.

## Releases

State the version, what changes for the user, and any steps for the administrator.

## Instructions for AI assistants

Each product repository contains the [AGENTS.md](templates/AGENTS.md) file from the templates, and a `CLAUDE.md` that imports it. They point here instead of repeating these rules.
