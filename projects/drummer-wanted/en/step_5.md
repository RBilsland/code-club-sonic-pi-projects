## Drums that never stop

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
A real drummer plays the kick, snare and hi-hat at the same time, each one with its own pattern. In Sonic Pi, you can give every drum its own loop. These loops play together and keep going until you stop them.
</div>
<div>

![Three robot arms, each one playing a different drum at its own speed: the kick slowly, the snare in between and the hi-hat quickly.](images/drummer-three-loops.png){:width="300px"}

</div>
</div>

### The hi-hat

--- task ---

Delete the code under the comments. Type in a `live_loop` for the hi-hat:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
use_bpm 100

live_loop :hihat do
  sample :drum_cymbal_closed
  sleep 0.5
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. The hi-hat ticks twice every beat and keeps going. Click on **Stop** (■) to stop it.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**live_loop**</span> is a loop that repeats forever. Each `live_loop` needs its own name, such as `:hihat`. Several live loops can play at the same time.
</p>

### Add the kick and snare

--- task ---

Under the hi-hat loop, add a loop for the kick drum and a loop for the snare:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 9
line_highlights: 10-19
---
end

live_loop :kick do
  sample :bd_haus
  sleep 2
end

live_loop :snare do
  sleep 1
  sample :sn_dolf
  sleep 1
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. You should hear a rock beat. Count along: "1, 2, 3, 4". The kick lands on 1 and 3, and the snare on 2 and 4. Click on **Stop** when you are done.

--- /task ---

--- collapse ---
---
title: How do the sleep numbers make a rhythm?
---

Each drum waits a different amount between hits. Musicians give these note lengths names:

| sleep | Note length | Used here by |
|---|---|---|
| `4` | Whole note (4 beats) | |
| `2` | Half note (2 beats) | Kick drum |
| `1` | Quarter note (1 beat) | |
| `0.5` | Eighth note (half a beat) | Hi-hat |

The snare starts with `sleep 1`, so it waits one beat before its first hit. That puts it on beats 2 and 4.

--- /collapse ---

### Change it while it plays

--- task ---

Click on **Run** and leave the beat playing. While it plays, change the hi-hat's `sleep 0.5` to `sleep 0.25`. Click on **Run** again.

The hi-hat changes without stopping the beat! This is called **live coding**: changing the music while it plays.

--- /task ---
