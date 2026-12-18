## The sunny ladder

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Lots of happy songs use notes from the same ladder. You build it from 60 up to 72 using a pattern of **big steps** (2) and **small steps** (1).
</div>
<div>

![A ladder with eight rungs. The gaps between rungs are labelled big, big, small, big, big, big, small from the bottom up.](images/sunny-ladder.png){:width="300px"}

</div>
</div>

### Work out the notes

The pattern is: **big, big, small, big, big, big, small**.

--- task ---

Start at 60. Add the step size each time to find the next note. Use the table to help you.

| Rung | Step | Note |
|---|---|---|
| 1 | start | 60 |
| 2 | big (+2) | 62 |
| 3 | big (+2) | ? |
| 4 | small (+1) | ? |
| 5 | big (+2) | ? |
| 6 | big (+2) | ? |
| 7 | big (+2) | ? |
| 8 | small (+1) | 72 |

--- /task ---

--- collapse ---
---
title: Check your answers
---

60, 62, 64, 65, 67, 69, 71, 72

--- /collapse ---

### Play the ladder

--- task ---

Put all eight notes into your list:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 4
---
play_pattern_timed [60, 62, 64, 65, 67, 69, 71, 72], [0.25]
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Does it sound sunny and finished? Try singing along: many people know it as "do, re, mi, fa, so, la, ti, do".

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Scale**</span> is the word musicians use for a ladder of notes made from a pattern of steps. This sunny one is called the **major** scale. Starting on C, it uses only the white keys of a piano.
</p>
