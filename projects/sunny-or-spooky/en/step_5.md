## The spooky ladder

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Change the pattern of steps and the mood changes too. The spooky ladder also goes from 60 to 72, but some of the small steps are in different places.
</div>
<div>

![A crooked ladder in a moonlit graveyard. The gaps between rungs are labelled big, small, big, big, small, big, big from the bottom up.](images/spooky-ladder.png){:width="300px"}

</div>
</div>

### Work out the notes

The pattern is: **big, small, big, big, small, big, big**.

--- task ---

Start at 60 and work out each note, just like the sunny ladder.

| Rung | Step | Note |
|---|---|---|
| 1 | start | 60 |
| 2 | big (+2) | ? |
| 3 | small (+1) | ? |
| 4 | big (+2) | ? |
| 5 | big (+2) | ? |
| 6 | small (+1) | ? |
| 7 | big (+2) | ? |
| 8 | big (+2) | 72 |

--- /task ---

--- collapse ---
---
title: Check your answers
---

60, 62, 63, 65, 67, 68, 70, 72

--- /collapse ---

### Play both ladders

--- task ---

Add a pause and the spooky ladder under the sunny one:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 1
line_highlights: 2-3
---
play_pattern_timed [60, 62, 64, 65, 67, 69, 71, 72], [0.25]
sleep 1
play_pattern_timed [60, 62, 63, 65, 67, 68, 70, 72], [0.25]
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Both ladders start and end on the same notes. Which one sounds sunny and which one sounds spooky?

--- /task ---

--- collapse ---
---
title: Spot the difference
---

Only three notes are different. In the spooky ladder, `64` becomes `63`, `69` becomes `68` and `71` becomes `70`. Each one is one small step lower. Three tiny changes make a big difference to the feeling.

--- /collapse ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Minor**</span> is the name musicians give to this spooky ladder: the **minor** scale. It is used in lots of sad, mysterious and scary music.
</p>
