# Threadform — 3D Garment Studio

A browser-based 3D T-shirt preview studio using Three.js.

## Features
- Procedural oversized T-shirt with a beveled silhouette and collar.
- Real-time orbit controls and front/back/side camera presets.
- Adjustable fabric color, wind strength, drape amplitude and motion speed.
- Procedural vertex-shader ripples, hanging sway and gust trigger.
- Editable chest print and PNG export.
- Responsive layout for desktop and mobile.

## Run locally
Serve the repository root with any static HTTP server, then open:

`/threadform-studio/`

For example:
```bash
python -m http.server 8000
```

## Live site
https://y-0736.github.io/threadform-studio/

## Technical note
The fabric movement is a real-time procedural shader approximation, not a full finite-element cloth solver. The garment is generated in Three.js, so no external model asset is required.
