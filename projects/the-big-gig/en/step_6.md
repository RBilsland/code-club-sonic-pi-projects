## Plan the show

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
In your gig, you will change the code while it plays to bring each part in and out. That is called **live coding**. The secret is one small word: `stop`.
</div>
<div>

![A robot at a mixing desk with three switches labelled drums, keys and singer, two switched on and one switched off.](images/gig-switches.png){:width="300px"}

</div>
</div>

### Switch a part off and on

--- task ---

Click on **Run** so your whole band is playing. Leave it playing.

--- /task ---

--- task ---

Type `stop` as the first line inside your singer's `live_loop`, then click on **Run** again:

--- code ---
---
language: sonic-pi
line_numbers: false
---
live_loop :singer, sync: :kick do
  stop
  use_synth :pluck
  play scale(:C5, :major_pentatonic).choose
  sleep 0.5
end
--- /code ---

**Test:** The singer goes quiet, but the rest of the band keeps playing.

--- /task ---

--- task ---

Delete the `stop` line and click on **Run** again.

**Test:** The singer comes back in, in time with the band.

--- /task ---

--- collapse ---
---
title: Why can I not just delete a loop?
---

Once a `live_loop` is playing, it keeps going until it reaches a `stop`, or until you click on the **Stop** button (■). Deleting its code and clicking on **Run** does **not** stop it. So always use `stop` to switch a part off during your show.

--- /collapse ---

### Get ready for the start

--- task ---

Look at your song plan. Put `stop` in every loop that does **not** play in your first section.

For example, if only the drums play in your intro, put `stop` in the keyboard and singer loops.

--- /task ---

--- task ---

Write your show plan as comments at the top of your code, so you remember what to do. For example:

--- code ---
---
language: sonic-pi
line_numbers: false
---
# Show plan
# Intro: drums only (4 bars)
# Verse: delete stop from keys (8 bars)
# Chorus: delete stop from singer (8 bars)
# Ending: add stop to drums and singer (2 bars), then press Stop
--- /code ---

--- /task ---
