## Tunes that always sound good

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Here is a musician's secret: if every note comes from the same ladder, the notes fit together. That means Sonic Pi can pick notes **at random** and the tune still sounds good.
</div>
<div>

![A robot pulling note cards out of a hat. Every card shows a note from the sunny ladder.](images/sunny-random-hat.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Type in this sunny random tune:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
use_synth :pluck
notes = scale(:C4, :major)
16.times do
  play notes.choose
  sleep 0.25
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Sonic Pi picks 16 notes from the sunny ladder. Does it sound like a tune?

--- /task ---

--- collapse ---
---
title: What does choose do?
---

`notes.choose` picks one note from the `notes` list at random. The loop does this 16 times, so you hear 16 random notes from the ladder.

--- /collapse ---

### Make it spooky

--- task ---

Change one word: `:major` to `:minor`. Change the synth to `:hollow` and the start note to `:C3` to make it extra spooky:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 4-5
---
use_synth :hollow
notes = scale(:C3, :minor)
16.times do
  play notes.choose
  sleep 0.25
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Same code, different ladder, completely different feeling.

--- /task ---

### Random, but the same

--- task ---

Click on **Run** a few more times. Do you hear the same tune each time?

--- /task ---

--- collapse ---
---
title: Why is the random tune the same every time?
---

Sonic Pi's random choices follow a hidden list of numbers that starts in the same place every time. So everyone in your club who runs this code hears exactly the same "random" tune.

To get a different tune, add this line at the top, then try other numbers:

--- code ---
---
language: sonic-pi
line_numbers: false
---
use_random_seed 7
--- /code ---

--- /collapse ---

--- task ---

Share your favourite tune. Click on the **Save and Share** button, then click on **Copy link** or **QR code**.

--- /task ---
