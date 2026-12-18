## Chords made for you

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Just like scales, Sonic Pi knows how to build chords. You tell it the starting note and the mood, and it works out the stack.
</div>
<div>

![A robot handing over a neat stack of three blocks labelled with notes.](images/keyboard-chord-builder.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Type in these two chords:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
play chord(:C4, :major)
sleep 1
play chord(:C4, :minor)
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. It should sound exactly like your sunny and spooky stacks starting on 60.

--- /task ---

--- collapse ---
---
title: What does chord do?
---

`chord(:C4, :major)` makes a list of notes for you: `[60, 64, 67]`. `chord(:C4, :minor)` makes `[60, 63, 67]`. The note name tells Sonic Pi where the bottom of the stack goes.

--- /collapse ---

### Meet the chord cards

Here are six chords that all come from the sunny ladder that starts on C. That means they all fit together.

| Card | Code | Mood |
|---|---|---|
| C | `chord(:C4, :major)` | Sunny, feels like home |
| F | `chord(:F3, :major)` | Sunny, warm |
| G | `chord(:G3, :major)` | Sunny, wants to go home |
| A minor | `chord(:A3, :minor)` | Spooky, thoughtful |
| D minor | `chord(:D4, :minor)` | Spooky, gentle |
| E minor | `chord(:E3, :minor)` | Spooky, dreamy |

--- task ---

Try each chord card. Change the code, click on **Run** and listen. Which ones do you like best?

--- /task ---
