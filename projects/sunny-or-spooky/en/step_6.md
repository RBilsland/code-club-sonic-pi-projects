## Let Sonic Pi build it

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Working out ladders by hand is a great way to understand them. Sonic Pi already knows lots of ladders, though, so it can build them for you on any starting note.
</div>
<div>

![A robot builder holding two finished ladders, one bright and one spooky.](images/sunny-builder.png){:width="300px"}

</div>
</div>

--- task ---

Replace your two lists with `scale`:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 4, 6
---
play_pattern_timed scale(:C4, :major), [0.25]
sleep 1
play_pattern_timed scale(:C4, :minor), [0.25]
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. It should sound exactly the same as the ladders you built by hand.

--- /task ---

--- collapse ---
---
title: What does scale do?
---

`scale(:C4, :major)` makes a list of notes for you. It starts on `:C4` (which is 60) and follows the sunny pattern of steps. It gives you exactly the list you worked out: 60, 62, 64, 65, 67, 69, 71, 72.

--- /collapse ---

### Start on a different note

--- task ---

Change `:C4` to another note in both lines, such as `:E3` or `:G4`.

**Test:** Click on **Run**. The ladders move higher or lower, but do they still sound sunny and spooky?

--- /task ---

--- collapse ---
---
title: Why do they still sound the same?
---

The pattern of big and small steps is the same, wherever you start. You found this out in Sirens and Signals: the shape of the jumps is what you recognise.

--- /collapse ---
