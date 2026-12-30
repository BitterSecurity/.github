# Profile artwork

The organization page is one drawing. `index.html` draws it in English and Korean, each for desktop and phone, and exports it to `profile/assets` as adjoining slices named `page-*.webp`, so every area can have its own link. `decepticon.js` does the same for Decepticon's README, in English, Korean and Turkish, and `projects.js` for AutoBot, Quantum Agent, portage and Vigilo. They share the section layouts in `kit.js` and write to `assets/readme` in the checkouts beside this one. The page also draws the link previews in `social/`. It needs current Chrome or Edge and network access for Google Fonts.

1. Edit the text at the top of the script in `index.html`: `LABEL`, `COPY`, `NAMES` or `LEADERS`. The other READMEs have their text in `decepticon.js` and `projects.js`.
2. Run `python3 art/render.py` and open the address it prints. The page renders every file and the tab title changes to **Done**. Add `?only=page`, `?only=social` or a project such as `?only=vigilo` to the address to draw one page.
3. Review the images, then update the matching links, `alt` attributes and text version in `profile/README.md` and `profile/README.ko.md`.

## Live numbers

Star counts and benchmark figures are not painted. Decepticon's `README stats` workflow draws those slices as SVG and publishes them to its `readme-stats` branch, for both pages. `live.py` lays them out: after changing their text or the height of anything above them, run `render.py` first, then `python3 art/live.py FONTS`, and commit the resulting `assets/readme/stats.json` in Decepticon.

## README markup

In every README the slices must touch: no spaces or line breaks between the tags, `align="top"` on every image, and equal widths within a row. GitHub does not open a closed fold when a link points inside it, so use `<details open>` for any section a slice links to.

The opening, research, AutoBot, Quantum Agent and Vigilo drawings, the founders' photos and the screenshots come from `source/`.
