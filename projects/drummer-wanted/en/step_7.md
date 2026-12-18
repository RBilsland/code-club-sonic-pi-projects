## Design your beat

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Drummers often plan their beats on a grid, with a mark where each drum hits. You can do the same in Sonic Pi: type an `x` for a hit and a `-` for a rest.
</div>
<div>

![A drum grid with three rows labelled kick, snare and hi-hat, and eight columns. Some squares are filled in with an x.](images/drummer-grid.png){:width="300px"}

</div>
</div>

### The drum grid

--- task ---

Delete the code under the comments. Type in this drum grid for a rock beat:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 1
---
use_bpm 100

live_loop :hihat do
  sample :drum_cymbal_closed if "xxxxxxxx".ring.tick == "x"
  sleep 0.5
end

live_loop :kick do
  sample :bd_haus if "x---x---".ring.tick == "x"
  sleep 0.5
end

live_loop :snare do
  sample :sn_dolf if "--x---x-".ring.tick == "x"
  sleep 0.5
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. It should sound like the rock beat you made in "Drums that never stop". Click on **Stop** when you are done.

--- /task ---

--- collapse ---
---
title: How does the grid work?
---

Each loop goes round every half a beat (`sleep 0.5`). Each time round, `.ring.tick` moves to the next character in the pattern. If the character is `x`, the drum plays. If it is `-`, the drum rests.

Eight characters with half a beat each make 4 beats: one bar of 4/4. Then the pattern starts again.

--- /collapse ---

### Choose a style

--- task ---

Choose a style card for your band, or invent your own. Change the `use_bpm` number and the three patterns to match.

| Style | use_bpm | Hi-hat | Kick | Snare |
| --- | --- | --- | --- | --- |
| Rock | 100 | `xxxxxxxx` | `x---x---` | `--x---x-` |
| Dance | 124 | `-x-x-x-x` | `x-x-x-x-` | `--x---x-` |
| Hip hop | 90 | `xxxxxxxx` | `x--x-x--` | `--x---x-` |
| Waltz (3/4) | 90 | `--x-x-` | `x-----` | `------` |

**Tip:** A waltz pattern has 6 characters, because 6 half beats make 3 beats.

--- /task ---

--- task ---

**Test:** Click on **Run**. Does it sound like the style you chose?

--- /task ---

### Make it yours

--- task ---

Now design your own beat. Change some `-` into `x`, or some `x` into `-`. Try:

+ An extra kick just before the snare
+ A gap in the hi-hat
+ A different sample for one of the drums
+ A faster or slower `use_bpm`

Use live coding: leave it playing and click on **Run** each time you change something.

--- /task ---

--- task ---

Share your beat. Click on the **Save and Share** button, then click on **Copy link** or **QR code**.

--- /task ---
