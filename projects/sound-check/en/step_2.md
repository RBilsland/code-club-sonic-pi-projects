## Wake up the robot

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Time to make your first sound. One line of code is all it takes to wake up the robot singer.
</div>
<div>

![The Sonic Pi web editor showing the code play 60.](images/sound-check-play-60.png){:width="300px"}

</div>
</div>

--- task ---

Open the [Sonic Pi editor for this project](https://sonic-pi.net/code.html#code=2AAA1AQAwlTrgleDgCfwMOE2vzB5ebcwcn-Q-JB9x7SwA1abTr8tqZUekBg){:target="_blank"} in a new tab.

It opens with two grey lines at the top. These are **comments**: notes for people reading the code. Sonic Pi ignores them.

Put on your headphones, or turn on your speakers.

--- /task ---

--- task ---

Click on the empty line under the comments. Type this line of code:

--- code ---
---
language: sonic-pi
line_numbers: true
---
play 60
--- /code ---

--- /task ---

--- task ---

**Test:** Click on the **Run** button (▶) at the top left of the editor. You should hear a short "beep". The robot is awake!

--- /task ---

--- collapse ---
---
title: I cannot hear anything
---

+ Check that your volume is turned up and your headphones are plugged in.
+ Some browsers only play sound after you click or tap on the page. Click (or on a tablet, tap) anywhere in the editor, then click on **Run** again.
+ Check that you typed `play 60` exactly, with a space between `play` and `60`.

--- /collapse ---

--- task ---

**Test:** Click on **Run** a few more times. Watch the **Scope** panel. It draws a picture of your sound as it plays.

--- /task ---
