## One note at a time

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
One note is a beep. Lots of notes, one after another, start to sound like singing. Let's teach the robot to warm up its voice.
</div>
<div>

![Five notes drawn as steps going up a staircase, labelled 60, 62, 64, 65 and 67.](images/sound-check-staircase.png){:width="300px"}

</div>
</div>

--- task ---

Delete your code. Type in three notes, each on its own line:

--- code ---
---
language: sonic-pi
line_numbers: true
---
play 60
play 64
play 67
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Do you hear three notes one after another, or something else?

--- /task ---

--- collapse ---
---
title: Why did they all play at once?
---

The computer is very fast! It plays every line at the same moment unless you tell it to wait. Notes played together like this make a rich sound. You will use that trick later in the path.

--- /collapse ---

### Wait between notes

`sleep` tells Sonic Pi to wait before it plays the next line. `sleep 1` means "wait for one beat".

--- task ---

Add a `sleep` line after each note:

--- code ---
---
language: sonic-pi
line_numbers: true
line_highlights: 2, 4
---
play 60
sleep 1
play 64
sleep 1
play 67
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Now the robot sings the notes one at a time.

--- /task ---

### The warm-up staircase

--- task ---

Make the robot climb a staircase of five notes. Change your code to this:

--- code ---
---
language: sonic-pi
line_numbers: true
---
play 60
sleep 0.5
play 62
sleep 0.5
play 64
sleep 0.5
play 65
sleep 0.5
play 67
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. `sleep 0.5` waits for half a beat, so the staircase is quicker.

Try `sleep 0.25` for a speedy warm-up, or `sleep 2` for a very sleepy one.

--- /task ---
