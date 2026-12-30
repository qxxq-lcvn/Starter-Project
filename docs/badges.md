# Badges and dividers

## Badges

| Badge | File name |
| :--- | :--- |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/docs-read-me-dark.svg"><img src="../assets/readme/badges/docs-read-me-light.svg" alt="docs read me"></picture> | `docs-read-me` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/good-first-issue-start-here-dark.svg"><img src="../assets/readme/badges/good-first-issue-start-here-light.svg" alt="good first issue start here"></picture> | `good-first-issue-start-here` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/hello-2027-dark.svg"><img src="../assets/readme/badges/hello-2027-light.svg" alt="hello 2027"></picture> | `hello-2027` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/license-mit-dark.svg"><img src="../assets/readme/badges/license-mit-light.svg" alt="license mit"></picture> | `license-mit` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/made-with-treats-dark.svg"><img src="../assets/readme/badges/made-with-treats-light.svg" alt="made with treats"></picture> | `made-with-treats` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/pull-requests-welcome-dark.svg"><img src="../assets/readme/badges/pull-requests-welcome-light.svg" alt="pull requests welcome"></picture> | `pull-requests-welcome` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/status-active-dark.svg"><img src="../assets/readme/badges/status-active-light.svg" alt="status active"></picture> | `status-active` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/status-in-progress-dark.svg"><img src="../assets/readme/badges/status-in-progress-light.svg" alt="status in progress"></picture> | `status-in-progress` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/status-napping-dark.svg"><img src="../assets/readme/badges/status-napping-light.svg" alt="status napping"></picture> | `status-napping` |
| <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/badges/version-0-1-0-dark.svg"><img src="../assets/readme/badges/version-0-1-0-light.svg" alt="version 0 1 0"></picture> | `version-0-1-0` |

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/badges/status-active-dark.svg">
  <img src="assets/readme/badges/status-active-light.svg" alt="">
</picture>
```

Make a new one:

```bash
python3 tools/corgi_kit.py badge version 1.2.0 --colour orange --icon paw
```

Colours: `pink`, `rose`, `orange`, `green`, `cream`, `plum`. Icons: `blossom`, `paw`, `heart`.

## Badges that update by themselves

The badges above are pictures, so their words change only when you make a new one. For live numbers, use [Shields.io](https://shields.io) in the same colours:

```markdown
![Latest release](https://img.shields.io/github/v/release/YOUR-USERNAME/YOUR-REPO?style=flat-square&labelColor=43262a&color=f0914b)
![Open issues](https://img.shields.io/github/issues/YOUR-USERNAME/YOUR-REPO?style=flat-square&labelColor=43262a&color=ef8199)
![Last commit](https://img.shields.io/github/last-commit/YOUR-USERNAME/YOUR-REPO?style=flat-square&labelColor=43262a&color=4f7a5b)
```

## Dividers

`petals`

<picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/dividers/petals-dark.svg"><img src="../assets/readme/dividers/petals-light.svg" alt=""></picture>

`paws`

<picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/dividers/paws-dark.svg"><img src="../assets/readme/dividers/paws-light.svg" alt=""></picture>

`branch`

<picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/dividers/branch-dark.svg"><img src="../assets/readme/dividers/branch-light.svg" alt=""></picture>

`nap`

<picture><source media="(prefers-color-scheme: dark)" srcset="../assets/readme/dividers/nap-dark.svg"><img src="../assets/readme/dividers/nap-light.svg" alt=""></picture>
