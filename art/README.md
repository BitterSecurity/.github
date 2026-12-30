# Profile artwork

The organization page is one drawing. `index.html` draws it in English and Korean, each for desktop and phone, and exports it to `profile/assets` as adjoining slices named `page-*.webp`, so every area can have its own link. It also draws Decepticon's README banner and the link previews in `social/`. It needs current Chrome or Edge and network access for Google Fonts.

1. Edit the text at the top of the script in `index.html`: `SCORE`, `STARS`, `LABEL`, `COPY`, `NAMES` or `LEADERS`.
2. Run `python3 art/render.py` and open the address it prints. The page renders every file and the tab title changes to **Done**.
3. Review the images, then update the matching links, `alt` attributes and text version in `profile/README.md` and `profile/README.ko.md`.

In both READMEs the slices must touch: no spaces or line breaks between the tags, `align="top"` on every image, and equal widths within a row.

The opening, research, AutoBot, Quantum Agent and Vigilo drawings and the founders' photos come from `source/`.
