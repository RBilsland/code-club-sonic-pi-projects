## Remember a number

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
What if you want your jingle higher or lower? Changing every `60` by hand is slow. Instead, you can give the starting note a name, then change it in one place.
</div>
<div>

![A box labelled start with the number 60 inside it.](images/sirens-variable-box.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Type in this jingle:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
start = 60
play start
sleep 0.5
play start + 7
sleep 0.5
play start + 12
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. You should hear three notes climbing up.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Variable**</span> is a name that stores a value, like a labelled box. `start = 60` puts `60` in a box called `start`. Every time Sonic Pi sees `start`, it uses whatever is in the box.
</p>

--- task ---

Change the number in the box. Try `start = 50`, then `start = 70`.

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 4
---
start = 50
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run** after each change. The whole jingle moves, but does it still sound like the same tune?

--- /task ---

--- collapse ---
---
title: Why does it still sound like the same tune?
---

The jumps stay the same size: `+ 7`, then `+ 5` more. The pattern of jumps gives a tune its shape, so you can start it on any note and still recognise it. That is how people with high and low voices can sing the same song together.

--- /collapse ---
