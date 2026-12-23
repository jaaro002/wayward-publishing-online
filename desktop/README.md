# Wayward Publishing: desktop site

A black and white computer desktop. Every icon is a normal link to a page; `src/app.js` opens those pages as windows you can drag, stack and close. Without JavaScript the links still work.

- `content/artists.json`: one entry per artist folder. `content/records.json`: the releases. `content/posts.json`: the journal.
- `build.py`: page copy, icons and their positions on the desktop.
- `src/`: styles and behaviour. `assets/`: photos, covers and the Archivo font (SIL Open Font License).
- `python3 build.py` writes `dist/`, ready for WordPress or any host. Add `--preview` for a single review file.

To add an artist: add an entry to `artists.json`, a cover plus a 220px greyscale `t-<slug>.jpg` to `assets/`, and a position in `POS` in `build.py`.

The earlier jukebox design is in `../jukebox/`.

## WordPress

1. `python3 build.py`, then import `dist/` with WordPress.com's static site import. Pages, posts and images become editable in WordPress.
2. `sh wordpress/build.sh wayward-desktop.zip`, then upload that plugin. It opens pages as windows and adds the clock, ticker controls and Spotify player.
3. The import does not carry journal categories over. Create Campaign notes, dylAn and Guides, assign the posts, and filter each list on the Journal page by its category.

## Bluehost

`sh bluehost/build.sh OUTPUT.zip` packages the built `dist/` as a plugin. Upload it in WordPress under Plugins > Add Plugin > Upload Plugin and activate it: the site is copied to `/wayward/`. Deactivating removes it. After changing the site, raise the version in `bluehost/wayward-site/wayward-site.php` (both places) so a re-upload refreshes the files.
