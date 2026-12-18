## Choose your chord journey

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
A song moves from chord to chord, like a journey with stops along the way. This is your chance to design the journey for your band.
</div>
<div>

![Four chord cards laid out in a row like stepping stones across a river, labelled C, G, A minor and F.](images/keyboard-journey.png){:width="300px"}

</div>
</div>

--- task ---

Delete the code under the comments. Type in this journey, which uses four of the chord cards:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
play chord(:C4, :major)
sleep 1
play chord(:G3, :major)
sleep 1
play chord(:A3, :minor)
sleep 1
play chord(:F3, :major)
sleep 1
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Does this journey sound familiar? These four chords appear in lots of pop songs.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Chord progression**</span> is what musicians call a journey of chords, one after another.
</p>

### Design your own journey

--- task ---

Choose four chord cards from the table in the last step. Put them in any order you like. You can use a card more than once.

Change the four `play chord` lines to your journey.

--- /task ---

--- task ---

**Test:** Click on **Run**. Listen to your journey. Move the cards around until you like it.

--- /task ---

--- task ---

Listen to how your journey **ends**. Try ending on C, then try ending on G.

Which one sounds finished? Which one sounds like a question waiting for an answer?

--- /task ---

--- collapse ---
---
title: Why does C sound finished?
---

The sunny ladder you are using starts on C, so C feels like home. Ending on C sounds like arriving home. Ending on G sounds like you are nearly home but not quite there, so it makes the listener want more. Songwriters use this to keep people listening.

--- /collapse ---
