# Whiteboard site

The landing page for [Whiteboard](https://github.com/CITROMOSEPER/Whiteboard), the free whiteboard that runs in your browser. The app itself lives at **https://citromoseper.github.io/Whiteboard/**; this repository is only the page that introduces it. It is kept separate, so an installed copy of the app always opens on the whiteboard, never on this page.

A plain static site: no trackers, nothing loaded from other servers. Every page exists in each of the app's 14 languages as real HTML, so search engines can read all of them.

- `content/`: the text, in 14 languages (`strings.json`, `strings-pages.json`) and the list of tutorials (`site.json`). Menu names in the tutorials match the app's own wording.
- `tools/build.py`: writes the pages from `content/`. Home, Features, Tutorials, Support and Privacy, English at the top level and the other languages under `hu/`, `de/`, and so on, plus `sitemap.xml`. Run `python tools/build.py` after changing any text, and commit the result.
- The privacy policy (`privacy/`) is written in English, which is the version that applies, and translated. Keep it true to what the app does: change it in `content/strings-pages.json` (`privT`, `pv1t`…) whenever the app starts sending data anywhere new.
- `css/site.css`: styles, with a light and a dark colour set.
- `js/site.js`:
  - Language: a language picked in the header is remembered; on a first visit, the English page goes to the browser's language.
  - Theme: follows the system until the switch in the header is used.
  - Tutorials: tabs and steps; `tutorials/#tutPdf` opens a topic directly.
- `img/shots/`: the tutorial screenshots, in light and dark versions.
- `fonts/`: Bricolage Grotesque, Inter and Caveat, self-hosted (SIL Open Font License, see `fonts/OFL.txt`).

## Remaking the clips

The home page's clip and the tutorials' steps are short recordings of the real app, made by a script: it opens the app in headless Chrome (or Edge), sets up each scene, then uses the app with a real mouse and keyboard while the browser's own screencast records it. A visible cursor shows each tap and drag. The result is animated WebP (it plays like a GIF, but is smaller and sharper), in light and dark versions.

```
pip install playwright pillow
python tools/clips.py                                       # every clip, from the published app
python tools/clips.py http://localhost:5173/ light hero shapes-snap   # a local copy, some clips, light only
```

The home page's clip is in `tools/clips.py` (`hero`), the tutorial clips in `tools/clip_scenes.py`; they write `img/hero-*.webp` and `img/shots/<step>-*.webp`. Each step's clip replaces the still that `tools/shots.py` (below) would make under the same name, so use one or the other for a step.

## Remaking the tutorial screenshots

The screenshots are taken from the real app. A script opens it in headless Chrome, builds each scene with the app's own objects and windows, and draws the red circles and arrows. Run it again after the app changes:

```
pip install playwright pillow
python tools/shots.py                      # uses the published app
python tools/shots.py http://localhost:5173/ start-tools pdf-menu   # a local copy, only some scenes
```

The scenes are defined in `tools/shots.py`; the drawing helpers are in `tools/shots.js`. The study buddy scenes give Nova its answers themselves, so no AI key is needed and nothing is sent anywhere. Until a change is published, take the new scenes from a local copy of the app (the second example).

## Trying it locally

```
python -m http.server 5174
```

Then open http://localhost:5174/.

## Licence

MIT, see `LICENSE`. The fonts keep their own licence (`fonts/OFL.txt`).
