## A list of notes

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
So far, every note has needed its own `play` line and its own `sleep` line. That is a lot of typing. A **list** lets you write lots of notes on one line.
</div>
<div>

![A shopping list with the numbers 60, 62, 64, 65 and 67 written on it instead of food.](images/sunny-list.png){:width="300px"}

</div>
</div>

--- task ---

Change `play 60` to this line:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 1
line_highlights: 1
---
play_pattern_timed [60, 62, 64, 65, 67], [0.25]
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. You should hear five notes climbing up, one after another.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**List**</span> is a set of values inside square brackets, separated by commas, such as `[60, 62, 64]`. It keeps the values in order.
</p>

--- collapse ---
---
title: How does play_pattern_timed work?
---

`play_pattern_timed` needs two lists:
+ The first list holds the notes to play: `[60, 62, 64, 65, 67]`
+ The second list holds how long to wait after each one: `[0.25]`

If the second list is shorter than the first, Sonic Pi starts it again from the beginning. So `[0.25]` means "wait 0.25 after every note".

--- /collapse ---

--- task ---

Change the second list to `[0.25, 0.5]`.

**Test:** Click on **Run**. The waits now take turns: short, long, short, long. It sounds bouncy!

--- /task ---

--- task ---

Change the second list back to `[0.25]` before you go on.

--- /task ---
