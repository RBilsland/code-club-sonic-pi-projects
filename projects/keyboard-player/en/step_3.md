## Three notes at once

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Remember in Sound Check, when notes without a `sleep` all played at once? That is exactly what a keyboard player wants. Pick the right three notes and they sound great together.
</div>
<div>

![A ladder of notes from 60 to 72. The rungs for 60, 64 and 67 are highlighted, skipping one rung each time.](images/keyboard-stack.png){:width="300px"}

</div>
</div>

### The sunny stack

To build a sunny stack, start on a note and add two jumps you already know: **+ 4** (bright) and **+ 7** (strong).

--- task ---

Change `play 60` to play a list of three notes:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 1
line_highlights: 1
---
play [60, 64, 67]
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. You should hear three notes at the same time, making one big, bright sound.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Chord**</span> is the name for two or more notes played together. A chord of three notes, like this one, is called a **triad**. This sunny one is a **major** chord.
</p>

### The spooky stack

--- task ---

Make a spooky stack. Use **+ 3** (a bit sad) instead of **+ 4**. Add a pause between the two chords:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 1
line_highlights: 2-3
---
play [60, 64, 67]
sleep 1
play [60, 63, 67]
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Only one note changed. Can you hear the mood change from sunny to spooky?

--- /task ---

--- collapse ---
---
title: Where do the notes come from?
---

Look back at your ladders from Sunny or Spooky?. A chord takes a rung, skips one, takes the next, skips one, takes the next.

+ On the sunny ladder (60, 62, 64, 65, 67 ...), that gives 60, 64, 67.
+ On the spooky ladder (60, 62, 63, 65, 67 ...), that gives 60, 63, 67.

So a sunny ladder makes a sunny chord, and a spooky ladder makes a spooky chord. Musicians call the spooky one a **minor** chord.

--- /collapse ---

--- task ---

Choose a different starting note for both chords, such as `55` or `65`. Remember to add 4 (or 3) and 7 to it.

**Test:** Click on **Run**. Do your chords still sound sunny and spooky?

--- /task ---
