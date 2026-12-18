## Level up and game over

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Games use short jingles to tell you how you are doing. Big jumps going up sound like winning. Small steps going down sound like losing. Make one of each for the band.
</div>
<div>

![Two game screens side by side. One says Level up with stars and arrows pointing up. The other says Game over with a sad face and arrows pointing down.](images/sirens-level-up.png){:width="300px"}

</div>
</div>

### Level up!

--- task ---

Under your siren, add a short pause and a level up jingle that jumps up quickly:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 11
line_highlights: 12-21
---
end
sleep 1

start = 60
play start
sleep 0.2
play start + 4
sleep 0.2
play start + 7
sleep 0.2
play start + 12
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. After the siren, you should hear a bright, quick jingle.

--- /task ---

### Game over

--- task ---

Add a pause and a game over jingle that creeps down in small steps. The last `sleep` is longer, so the final note hangs sadly:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 21
line_highlights: 22-32
---
play start + 12
sleep 1.5

start = 67
play start
sleep 0.5
play start - 1
sleep 0.5
play start - 2
sleep 0.5
play start - 3
sleep 1.5
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run** and listen to all three sound effects.

--- /task ---

--- collapse ---
---
title: Why can I use start twice?
---

`start = 67` puts a new number in the box. The level up jingle has already finished, so the game over jingle uses the new value.

--- /collapse ---

--- task ---

Share your sound effects. Click on the **Save and Share** button, then click on **Copy link** or **QR code**.

--- /task ---
