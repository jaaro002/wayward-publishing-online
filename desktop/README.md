# Wayward Publishing: desktop site

A black and white computer desktop. Every icon is a normal link to a page; `src/app.js` opens those pages as windows you can drag, stack and close. Without JavaScript the links still work.

- `content/artists.json`: one entry per artist folder. `content/records.json`: the releases. `content/posts.json`: the journal.
- `build.py`: page copy, icons and their positions on the desktop.
- `src/`: styles and behaviour. `assets/`: photos, covers and the Archivo font (SIL Open Font License).
- `python3 build.py` writes `dist/`, ready for WordPress or any host. Add `--preview` for a single review file.

To add an artist: add an entry to `artists.json`, a cover plus a 220px greyscale `t-<slug>.jpg` to `assets/`, and a position in `POS` in `build.py`.

The earlier jukebox design is in `../jukebox/`.
