# My Golf

Web app (single `index.html`) served by GitHub Pages at https://mygolf-app.github.io/my-golf. Data in Firebase (project `mi-golf-9a01a`). Courses catalogue in `courses.json`. UI is in Spanish in the source; the English version comes from the translation dictionary in the `idioma / language` script in `<head>` — add any new visible text there too.

## Deploy
1. Bump `APPV` in `index.html` (`const APPV='YYYYMMDDHHMMSS'`) so installed apps update themselves.
2. Commit and push to `main`.

## Demo (keep it in sync)
- Live demo, always up to date: https://mygolf-app.github.io/my-golf/demo.html (iPhone frame around `./?demo=1&framed=1`; `?demo=1` loads `demo.js`, fake data, no Firebase, nothing saved).
- Claude artifact "My Golf · Demo" (slug `1d0f93e4-fa1f-4d20-8265-60de83f6a381`, pinned in the owner's sidebar): after every deploy run `python3 tools/build_demo_artifact.py` and republish the 4 files in `_demo_artifact/` to that artifact (publish_files, mode patch).
