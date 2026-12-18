## Same letter, higher up

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
There are lots of Cs on a piano. They sound like members of the same family: one is small and squeaky, one is medium, and one is big and deep. The number after the letter tells Sonic Pi which family member you want.
</div>
<div>

![A long piano keyboard with three Cs highlighted and labelled C3, C4 and C5.](images/sound-check-octaves.png){:width="300px"}

</div>
</div>

--- task ---

Delete your code. Play three Cs, from low to high:

--- code ---
---
language: sonic-pi
line_numbers: true
---
play :C3
sleep 1
play :C4
sleep 1
play :C5
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Each note is higher, but do they sound alike? Try singing along.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Octave**</span> is the word musicians use for the jump from one note to the next note with the same letter, such as from `:C4` up to `:C5`. When men and women sing the same song together, they are often singing an octave apart.
</p>

--- task ---

Change the `4`s in your staircase to `5`s. Then try `3`s.

--- code ---
---
language: sonic-pi
line_numbers: true
---
play :C5
sleep 0.5
play :D5
sleep 0.5
play :E5
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run** each time. It is the same staircase, just higher or lower.

--- /task ---

### The keys in between

The black keys on a piano have names too. Add `s` after the letter for the black key just above it, or `b` for the black key just below.

--- task ---

Add these two notes to the end of your code:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 5
line_highlights: 6-8
---
play :E5
sleep 0.5
play :Cs4
sleep 0.5
play :Eb4
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Can you hear that these notes sound a little different from the white key notes?

--- /task ---

--- collapse ---
---
title: What do s and b stand for?
---

Musicians call these notes **sharp** (`s`) and **flat** (`b`). `:Cs4` is "C sharp" and `:Eb4` is "E flat".

--- /collapse ---
