# Design

Everything looks like cut paper: flat shapes, soft shadows, one corgi and a few blossoms. The corgi and the flowers keep the same colours by day and by night.

| Part | Light | Dark |
| :--- | :--- | :--- |
| Paper | `#fff6f0` | `#2a1c30` |
| Panel | `#ffe0dc` | `#3b2a42` |
| Title | `#d9455f` | `#ff9db2` |
| Text | `#43262a` | `#ffeef0` |
| Moon | `#fff3d9` | `#fff0c4` |

The full list is in [`palette.json`](../assets/brand/palette.json).

## Light and dark pictures

GitHub swaps the picture to match the reader's theme when you write it like this:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/banners/project-dark.svg">
  <img src="assets/readme/banners/project-light.svg" alt="Say what the picture shows" width="100%">
</picture>
```

## New words on a banner

```bash
python3 tools/corgi_kit.py banner project "Tiny Planner" "A small planner for busy days"
```

Long titles shrink to fit.
