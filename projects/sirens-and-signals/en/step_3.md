## Small steps

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
What is the smallest step you can take from one note to the next? Let's find out, then use it to make a creepy sound that sneaks up on you.
</div>
<div>

![A piano keyboard with two keys right next to each other highlighted: a white key labelled 60 and the black key beside it labelled 61.](images/sirens-small-step.png){:width="300px"}

</div>
</div>

--- task ---

Add a `sleep` and a second note under `play 60`:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 5-6
---
play 60
sleep 0.5
play 61
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. The two notes are very close together. Can you hear the difference?

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Semitone**</span> is the name for the smallest step between two notes, such as from `60` to `61`. On a piano, it is the jump from one key to the very next key, black or white.
</p>

### Use maths

Sonic Pi can do maths for you. `60 + 1` is the same as `61`.

--- task ---

Change `61` to `60 + 1`:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 6
---
play 60
sleep 0.5
play 60 + 1
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. It should sound exactly the same as before.

--- /task ---

### The creepy climb

--- task ---

Add two more small steps, so the notes climb up one semitone at a time:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 7-10
---
play 60
sleep 0.5
play 60 + 1
sleep 0.5
play 60 + 2
sleep 0.5
play 60 + 3
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Small steps one after another sound like something creeping closer. Film makers use this trick in scary scenes.

--- /task ---

--- task ---

Try going **down** instead. Change every `+` to `-`.

**Test:** Click on **Run**. Does creeping down sound different from creeping up?

--- /task ---
