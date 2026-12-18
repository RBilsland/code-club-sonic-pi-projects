## The robot's first song

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
The robot has warmed up. Now it is ready to sing a song that everyone knows: "Twinkle, Twinkle, Little Star".
</div>
<div>

![A cartoon robot singing on a small stage with stars above its head.](images/sound-check-robot-song.png){:width="300px"}

</div>
</div>

--- task ---

Delete your code. Type in the first line of the song:

--- code ---
---
language: sonic-pi
line_numbers: true
---
play :C4
sleep 0.5
play :C4
sleep 0.5
play :G4
sleep 0.5
play :G4
sleep 0.5
play :A4
sleep 0.5
play :A4
sleep 0.5
play :G4
sleep 1
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Do you recognise the tune?

The last note has `sleep 1`, so it lasts longer. That helps the tune sound like it has finished a line.

--- /task ---

--- task ---

Add the second line of the song to the end of your code. Here are the notes:

`:F4` `:F4` `:E4` `:E4` `:D4` `:D4` `:C4`

Remember to add a `sleep 0.5` after each note, and a longer `sleep 1` after the last one.

--- /task ---

--- collapse ---
---
title: Show me the code
---

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 15
---
play :F4
sleep 0.5
play :F4
sleep 0.5
play :E4
sleep 0.5
play :E4
sleep 0.5
play :D4
sleep 0.5
play :D4
sleep 0.5
play :C4
sleep 1
--- /code ---

--- /collapse ---

--- task ---

**Test:** Click on **Run** and listen to the whole song.

--- /task ---

--- task ---

Make it your own! You could:
+ Change all the `4`s to `5`s so the robot sings higher
+ Make the `sleep` numbers smaller so the robot sings faster
+ Change one or two notes and see if the tune still sounds good

--- /task ---

--- task ---

Share your song. Click on the **Save and Share** button at the top of the editor, then click on **Copy link**. Send the link to a friend or your Code Club leader so they can play it.

You can also click on **QR code** so someone can scan your song with a phone or tablet.

--- /task ---
