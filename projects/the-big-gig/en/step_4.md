## Bring in the band

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Now build your band using your plan. Each member gets their own `live_loop`. Use the reminders below if you need them, but make your own choices.
</div>
<div>

![Three robot band members walking onto a stage one after another: the drummer first, then the keyboard player, then the singer.](images/gig-band-arrives.png){:width="300px"}

</div>
</div>

--- task ---

Add `use_bpm` with your chosen speed under the comment lines.

--- /task ---

### The drummer

--- task ---

Add your drummer. Use a `live_loop` for each drum, like you did in Drummer Wanted.

--- /task ---

--- collapse ---
---
title: "Reminder: a drum loop"
---

--- code ---
---
language: sonic-pi
line_numbers: false
---
live_loop :kick do
  sample :bd_haus if "x---x---".ring.tick == "x"
  sleep 0.5
end
--- /code ---

--- /collapse ---

--- task ---

**Test:** Click on **Run**. Does your drummer play the style you planned? Click on **Stop** when you are done.

--- /task ---

### The keyboard player

--- task ---

Add your keyboard player in a new `live_loop` with your chord journey. Add `sync: :kick` after its name, so it starts in time with the drums.

--- /task ---

--- collapse ---
---
title: "Reminder: a keyboard loop"
---

--- code ---
---
language: sonic-pi
line_numbers: false
---
live_loop :keys, sync: :kick do
  use_synth :piano
  chords = [chord(:C4, :major), chord(:G3, :major), chord(:A3, :minor), chord(:F3, :major)]
  play chords.tick, release: 2
  sleep 2
end
--- /code ---

Each chord lasts 2 beats, so 4 chords make 8 beats: 2 bars of 4/4.

--- /collapse ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**sync**</span> makes a live loop wait for another loop before it starts. `sync: :kick` means "wait for the kick loop, then start together", so your band stays in time.
</p>

### The singer

--- task ---

Add your singer in a third `live_loop`, also with `sync: :kick`. Use your chosen ladder, so the notes fit with the chords.

--- /task ---

--- collapse ---
---
title: "Reminder: a singer loop"
---

--- code ---
---
language: sonic-pi
line_numbers: false
---
live_loop :singer, sync: :kick do
  use_synth :pluck
  play scale(:C5, :major_pentatonic).choose
  sleep 0.5
end
--- /code ---

You could also use `play_pattern_timed` with a tune you have written, or `.tick` to climb up the ladder.

--- /collapse ---

--- task ---

**Test:** Click on **Run**. Does everyone play together and stay in time? Click on **Stop** when you are done.

--- /task ---

--- collapse ---
---
title: My band is out of time
---

+ Check that every loop except the kick has `sync: :kick` after its name.
+ Add up the `sleep` numbers in each loop. Each time round should last a whole number of beats, such as 1, 2, 4 or 8. If one loop takes 3.5 beats, it will drift out of time.
+ Make sure each loop has a different name.

--- /collapse ---
