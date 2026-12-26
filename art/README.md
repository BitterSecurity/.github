# Profile artwork

`index.html` draws the project cards in `profile/assets`, Decepticon's README banner and the link previews in `social/`. It needs a current browser and network access for Google Fonts.

1. Edit `SCORE` or `LABEL` at the top of the script in `index.html`.
2. Run `python3 art/render.py` and open the address it prints. The page renders every file and the tab title changes to **Done**.
3. Review the images, then update the matching text and `alt` attributes in `profile/README.md` and `profile/README.ko.md`.

AutoBot, Quantum Agent and Vigilo reuse the original drawings in `source/`; only their labels are redrawn. The header, research and leadership images are not generated here.
