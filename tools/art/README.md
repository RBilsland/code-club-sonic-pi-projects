# Illustrations

The drawings and annotated screenshots used in every project are made by the code in this folder. Change a drawing here, rebuild, and copy the result into the project's `en/images/` folder.

| File | What it does |
|---|---|
| `kit.py` | Shared drawing pieces: the robot band members, piano keyboard, ladders, drum kit, notes, stage |
| `banners.py` | The six project banners, drawn at any size |
| `steps.py` | The step illustrations for each project |
| `build.py` | Renders everything into `out/<project>/en/images/`, and the wide page headers into `out/assets/headers/` (copy those to `assets/headers/`) |
| `shots/` | Screenshots of the Sonic Pi web editor, used for the starter and Sound Check pictures |

## Rebuild

1. Install the drawing library: `pip install cairocffi pillow fonttools brotli`
2. Install the Fredoka font (any way you like; the code asks for the family name `Fredoka Light`, which is how the Fontsource files register). One way:
   ```
   npm pack @fontsource/fredoka@5
   tar xzf fontsource-fredoka-*.tgz
   python3 -c "from fontTools.ttLib import TTFont
   for w in (500,600,700):
       f=TTFont(f'package/files/fredoka-latin-{w}-normal.woff2'); f.flavor=None; f.save(f'Fredoka-{w}.ttf')"
   ```
   Then install the `.ttf` files on your computer.
3. From this folder, run `python3 build.py`.

Banners are 1200 x 600 pixels. Page headers are 1600 x 400 and are cropped to fit the screen, so keep the important part of each drawing in the middle. Step pictures are 600 x 400. Screenshots are cropped to 540 x 300 to show the toolbar and code, except the finished Sound Check screenshot (800 x 600). All are shown at 300 pixels wide in the steps.

## Screenshots

If the Sonic Pi web editor changes, open each project's starter link from its README, take an 800 x 600 screenshot and replace the matching file in `shots/`. `build.py` adds the pink Run and Stop labels.
