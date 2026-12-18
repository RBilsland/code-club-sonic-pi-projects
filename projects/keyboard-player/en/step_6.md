## Keep it going

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
A keyboard player plays the journey round and round while the band plays along. You could copy and paste the chords again and again, but a list and a loop are much neater.
</div>
<div>

![A circular track with four chord cards on it and a robot riding round and round.](images/keyboard-loop.png){:width="300px"}

</div>
</div>

--- task ---

Put your four chords into a list called `chords`. Use your own journey, not this one:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
chords = [chord(:C4, :major), chord(:G3, :major), chord(:A3, :minor), chord(:F3, :major)]
--- /code ---

**Tip:** Each chord is separated by a comma, and the whole list goes inside square brackets. Keep it all on one line.

--- /task ---

--- task ---

Under the list, add a loop that plays the next chord each time round:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 5-8
---
chords = [chord(:C4, :major), chord(:G3, :major), chord(:A3, :minor), chord(:F3, :major)]
8.times do
  play chords.tick
  sleep 1
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Your journey should play twice: eight chords in all.

--- /task ---

--- collapse ---
---
title: What does tick do?
---

`chords.tick` gives you the next item in the list each time it runs: the first chord, then the second, then the third and so on. When it reaches the end of the list, it starts again from the beginning. That is why the journey plays twice in 8 goes round the loop.

--- /collapse ---

--- collapse ---
---
title: I see an error
---

+ Check that every `chord(...)` has a comma after it, except the last one.
+ Check that the list starts with `[` and ends with `]`.
+ Check that you have `end` after `sleep 1`.

--- /collapse ---
