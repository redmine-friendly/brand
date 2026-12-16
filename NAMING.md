# Naming

## Products

| Public name | Repository | Short name |
|---|---|---|
| Redmine Friendly Theme | `redmine_friendly_theme` | Theme |
| Redmine Friendly Support | `redmine_friendly_support` | Support |
| Redmine Friendly Checklists | `redmine_friendly_checklists` | Checklists |
| Redmine Friendly My Work | `redmine_friendly_my_work` | My Work |
| Redmine Friendly Recurring Tasks | `redmine_friendly_recurring_tasks` | Recurring Tasks |

The pattern for a new product is **Redmine Friendly {Product Name}** and `redmine_friendly_{product_name}`.

## Rules

- Name a plugin after what the user does with it.
- Use the full name in the README heading, the page title and the plugin registration. The short name is enough in navigation and under the logo.
- Explain at the first mention that Support is the companion plugin of the Theme. Call a section that offers assistance *Help* or *Report an issue*, so that it is not confused with the product.
- Keep the abbreviation RF for code.
- Do not use the word *Official*.

## Released identifiers stay

Do not rename the repositories, plugin identifiers, Ruby modules, database tables or installation directories of released products. Existing installations depend on them. The theme, for example, is installed into a directory named `redmine_friendly`.

## Forks

A fork of an external project keeps its name, its authors and its own visual identity. It does not get the Redmine Friendly name or a product icon.
