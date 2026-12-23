# Wayward Publishing jukebox site

A static site: `python3 build.py` writes it to `dist/` (no dependencies). Add `--preview` for a single-file review copy.

- `content/posts.json`: journal posts, recovered from the 2024 site
- `content/records.json`: releases. Add `"img": "file.jpg"` (in `assets/`) to replace a plain Wayward sleeve with real cover art
- `build.py`: page copy and layout
- `src/`: styles and script

To put it on WordPress.com, zip the contents of `dist/` so `index.html` is at the top of the zip.
