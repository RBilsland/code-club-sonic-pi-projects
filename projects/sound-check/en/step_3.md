## High and low

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
The robot can sing high squeaky notes and low growly notes. The number after `play` tells it which note to sing.
</div>
<div>

![A cartoon robot with a small, high speech bubble for a big number and a large, low speech bubble for a small number.](images/sound-check-high-low.png){:width="300px"}

</div>
</div>

--- task ---

Change `60` to `80`.

--- code ---
---
language: sonic-pi
line_numbers: true
line_highlights: 1
---
play 80
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Is the note higher or lower than before?

--- /task ---

--- task ---

Now change the number to `40`.

--- code ---
---
language: sonic-pi
line_numbers: true
line_highlights: 1
---
play 40
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. What happened this time?

--- /task ---

--- collapse ---
---
title: What did you notice?
---

Bigger numbers make **higher** notes. Smaller numbers make **lower** notes.

--- /collapse ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**MIDI numbers**</span> are the numbers that computers and electronic keyboards use for notes. Every key on a piano has its own number. The middle of a piano is around `60`. Musicians, game makers and film composers all use MIDI numbers to tell their computers which notes to play.
</p>

--- task ---

Explore! Try lots of different numbers. Find:
+ The highest note you can still hear comfortably
+ The lowest growl you can hear
+ A note that sounds like the robot saying "Hello?"

**Tip:** Keep the volume low when you try very high numbers.

--- /task ---
