## Big jumps

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Small steps sound creepy. What happens when you jump further? Every jump size has its own feeling, and you are going to test them.
</div>
<div>

![A frog jumping between lily pads labelled with numbers. Short hops are labelled 1 and 2, and longer leaps are labelled 7 and 12.](images/sirens-big-jumps.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Type in a jump of 12:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
play 60
sleep 0.5
play 60 + 12
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Does the second note sound familiar?

--- /task ---

--- collapse ---
---
title: Why does it sound familiar?
---

`60 + 12` is `72`, which is `:C5`. A jump of 12 takes you to the **same letter, one octave higher**, just like `:C4` to `:C5` in Sound Check. There are always 12 small steps between one C and the next C.

--- /collapse ---

### Test the jumps

--- task ---

Change `12` to each number in the table. Click on **Run** after each change, and listen.

| Jump | What do you think it sounds like? |
|---|---|
| `+ 2` | |
| `+ 3` | |
| `+ 4` | |
| `+ 6` | |
| `+ 7` | |
| `+ 12` | |

**Tip:** There are no wrong answers. Many people say `+ 7` sounds strong, like a fanfare, `+ 4` sounds bright, `+ 3` sounds a bit sad and `+ 6` sounds strange, like an alarm. Do you agree?

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Interval**</span> is the word musicians use for the jump between two notes. They measure it in semitones and give each size a name. A jump of 12 is an **octave**, and a jump of 7 is called a **fifth**.
</p>

--- task ---

Pick your favourite jump. Leave it in your code for now.

--- /task ---
