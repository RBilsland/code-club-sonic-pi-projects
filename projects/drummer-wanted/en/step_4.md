## Keep the beat

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
The most important job of a drummer is to keep a steady beat, so the rest of the band knows when to play. It is like a heartbeat for the music.
</div>
<div>

![A heart beating steadily with four pulses marked along a line, each labelled with a number from 1 to 4.](images/drummer-heartbeat.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Make the kick drum play a steady beat:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 1
---
8.times do
  sample :bd_haus
  sleep 1
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Tap your foot along. Each thump is one **beat**.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Pulse**</span> is the steady beat that runs through a piece of music, like a heartbeat. In Sonic Pi, `sleep 1` waits for exactly one beat.
</p>

### Change the speed

--- task ---

Add `use_bpm` at the top to choose how fast the beats go:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 1
line_highlights: 1
---
use_bpm 120
8.times do
  sample :bd_haus
  sleep 1
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. The beat is faster, even though the code still says `sleep 1`.

Try `use_bpm 60` and `use_bpm 160`. Which speed would suit a lullaby? Which would suit a race?

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Tempo**</span> is the speed of the beat. It is measured in **BPM**, which means beats per minute. `use_bpm 60` gives one beat every second, just like a clock ticking.
</p>

--- collapse ---
---
title: Why does use_bpm change sleep?
---

`sleep 1` always means "wait one beat". `use_bpm` decides how long a beat is. At 60 BPM a beat lasts one second, and at 120 BPM it lasts half a second. So you can change the speed of a whole song by changing one number.

--- /collapse ---
