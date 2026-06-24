# 🟩 Minecraft Bros.

A free, Minecraft-skinned **Super Mario Bros.** platformer with **50 levels** — runs entirely in the browser, installable as an app, and playable offline.

**▶ [Play it live](https://theoneandonlyjacej-cmyk.github.io/minecraft-bros/)**

![Creeper icon](icon-192.png)

## Features

- **Play as Steve** — run, sprint, and variable-height jumps across blocky worlds
- **Mobs** — stomp creepers & zombies, dodge arrow-firing skeletons
- **Emeralds** — collect them and bust open `?` blocks (100 = extra life)
- **Power-ups** — Golden Apple (tougher + smash planks) and the Bow (fire arrows)
- **End portal** goal each level, with lava pits and bottomless gaps to clear
- **50 levels** across 10 worlds with ramping difficulty
- **Progress saved** automatically (localStorage)
- **PWA** — installable on iPhone/desktop, works offline
- **Touch controls** auto-appear on phones & tablets

## Controls

| Key | Action |
|-----|--------|
| ← → / A D | Move |
| Space / ↑ / W | Jump |
| Shift | Sprint |
| X | Shoot bow |
| Esc | Level select |

## Run locally

The service worker and "Add to Home Screen" need the files served over http (not `file://`):

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

## Files

- `index.html` — landing page
- `play.html` — the game (all 50 levels)
- `manifest.webmanifest`, `sw.js` — PWA manifest + offline service worker
- `icon-*.png`, `favicon-32.png` — app icons (creeper face)
- `gen_icons.py` — regenerates the icons (Python stdlib only)

---

Fan-made project. Not affiliated with Mojang or Nintendo.
