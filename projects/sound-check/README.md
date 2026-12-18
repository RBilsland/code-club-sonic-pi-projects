# Sound Check

Project 1 of 6 in the **Start a Band** path: a browser-based Sonic Pi path for Code Club (ages 9 to 13).

| Stage | Project |
|---|---|
| Explore 1 | **Sound Check** (this project) |
| Explore 2 | Sirens and Signals |
| Explore 3 | Sunny or Spooky? |
| Design 1 | Keyboard Player |
| Design 2 | Drummer Wanted |
| Invent | The Big Gig |

## Hidden learning
- How high or low a note sounds; bigger numbers are higher
- MIDI numbers and note names (`:C4` = `60`)
- Octaves (C3, C4, C5) and sharps and flats (`s`, `b`)
- Notes in sequence make a tune; `sleep` controls timing

## Coding learning
- `play`, `sleep`, symbols versus numbers, sequence, `use_synth` (challenge)

## Before publishing
- The finished example (step 1) and completed project link (step 9) use a Sonic Pi share link. If you change the solution, make a new link with **Save and Share > Copy link** and replace it in both steps.
- Replace the `TODO` link to the next project in step 10 once it is published.
- Create the images listed in `en/images/IMAGES-TO-CREATE.md`.
- Test every step in Chrome, Edge, Firefox and Safari, including on a tablet.
- Set `listed: true` in `meta.yml` once tested.

No starter project is needed. Step 2 links to a Sonic Pi share link that opens a clean buffer with two comment lines:

https://sonic-pi.net/code.html#code=2AAA1AQAwlTrgleDgCfwMOE2vzB5ebcwcn-Q-JB9x7SwA1abTr8tqZUekBg

Always link learners to a share link like this, never to plain https://sonic-pi.net/code.html. Sonic Pi saves buffers in the browser, so a plain link reopens whatever was there last, such as the finished demo from step 1. A share link always opens its own code, in an empty buffer if needed.

To preview, run `python3 tools/build_site.py` from the repository folder and open `site/sound-check/index.html`.
