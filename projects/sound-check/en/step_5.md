## Notes have names

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Numbers work, but musicians usually give notes **names**. The names use the letters A, B, C, D, E, F and G. Sonic Pi understands note names too.
</div>
<div>

![A piano keyboard with the white keys labelled C, D, E, F, G, A and B. The C in the middle is labelled C4 and 60.](images/sound-check-keyboard.png){:width="300px"}

</div>
</div>

--- task ---

Make a new line at the end of your code. Type in this note:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 9
line_highlights: 10-11
---
play 67
sleep 1
play :C4
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Listen to the last note. Does it sound like the first note of the staircase?

--- /task ---

--- collapse ---
---
title: Why does it sound the same?
---

`:C4` and `60` are the **same note**. They are just two ways of writing it, like writing "five" or "5".

+ `C` is the letter name of the note.
+ `4` tells Sonic Pi which C you mean, because there are lots of Cs on a piano.
+ The `:` at the start tells Sonic Pi that this is a name, not a number.

--- /collapse ---

--- task ---

Change the warm-up staircase so it uses note names instead of numbers:

--- code ---
---
language: sonic-pi
line_numbers: true
---
play :C4
sleep 0.5
play :D4
sleep 0.5
play :E4
sleep 0.5
play :F4
sleep 0.5
play :G4
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. It should sound exactly the same as your number staircase.

--- /task ---

--- collapse ---
---
title: Can I see all the names and numbers?
---

| Name | `:C4` | `:D4` | `:E4` | `:F4` | `:G4` | `:A4` | `:B4` | `:C5` |
|---|---|---|---|---|---|---|---|---|
| Number | 60 | 62 | 64 | 65 | 67 | 69 | 71 | 72 |

--- /collapse ---
