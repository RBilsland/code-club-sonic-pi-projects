## Count in threes

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Most pop and rock music counts in fours: "1, 2, 3, 4". Some music counts in threes instead: "1, 2, 3, 1, 2, 3". It makes the music sway, like people dancing a waltz.
</div>
<div>

![Two rows of footprints. The top row has groups of four, the bottom row has groups of three with the first step of each group bigger than the others.](images/drummer-threes.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Type in a beat that counts in threes:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
use_bpm 90

live_loop :kick do
  sample :bd_haus
  sleep 3
end

live_loop :hihat do
  sleep 1
  sample :drum_cymbal_closed
  sleep 1
  sample :drum_cymbal_closed
  sleep 1
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Count along: "**1**, 2, 3, **1**, 2, 3". The kick lands on every 1. It sounds like "oom, pah, pah". Click on **Stop** when you are done.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Time signature**</span> tells musicians how many beats to count before starting again. Counting in fours is written **4/4**, and counting in threes is written **3/4**. Each group of beats is called a **bar**.
</p>

--- task ---

Compare the two. Think about which one you would choose for a marching band, and which one for a dance at a ball.

--- /task ---
