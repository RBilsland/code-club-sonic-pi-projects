## Nee-naw!

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
A siren swaps between a high note and a low note, over and over. You could type the same lines again and again, but a **loop** can do the repeating for you.
</div>
<div>

![A cartoon fire engine with a flashing light and the words nee and naw coming out of its siren.](images/sirens-nee-naw.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Make one nee-naw:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
high = 72
low = high - 5
play high
sleep 0.5
play low
sleep 0.5
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. You should hear one "nee-naw".

--- /task ---

### Repeat it with a loop

--- task ---

Put `3.times do` above the notes and `end` below them. Add two spaces at the start of each line in between, so you can see what is inside the loop:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 6, 11
---
high = 72
low = high - 5
3.times do
  play high
  sleep 0.5
  play low
  sleep 0.5
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. How many times does the siren go nee-naw?

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Loop**</span> is code that repeats. `3.times do` repeats everything between `do` and `end` three times.
</p>

--- collapse ---
---
title: I see an error
---

+ Check that you have `end` after the last line of the loop.
+ Check that `3.times do` has a full stop between `3` and `times`.

--- /collapse ---

### Make it your own siren

--- task ---

Try these changes, one at a time. Click on **Run** after each one.

+ Change `3.times` to `6.times` for a longer siren.
+ Change both `sleep 0.5` lines to `sleep 0.25` for an urgent siren.
+ Change `high - 5` to `high - 6` for a strange alarm.
+ Change `high = 72` to a different number. The whole siren moves.

--- /task ---
