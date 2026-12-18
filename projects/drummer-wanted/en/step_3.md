## Meet the drum kit

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Drums are not notes. Instead of `play`, you use `sample` to play a recording of a real sound. Sonic Pi has lots of drum recordings built in.
</div>
<div>

![A drum kit with three parts labelled: the big kick drum at the bottom, the snare drum in the middle and the hi-hat cymbals on a stand.](images/drummer-kit.png){:width="300px"}

</div>
</div>

--- task ---

Click on the empty line under the comments. Type in the three main drums of a drum kit:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
---
sample :bd_haus
sleep 1
sample :sn_dolf
sleep 1
sample :drum_cymbal_closed
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. You should hear a low thump, a sharp crack and a short tick.

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Sample**</span> is a recording of a sound that you can play back. Sonic Pi has hundreds of samples. Drums, claps and other sounds made by hitting things are called **percussion**.
</p>

--- collapse ---
---
title: What does each drum do?
---

| Drum | Sample | Its job in the band |
|---|---|---|
| Kick drum | `:bd_haus` | A low thump you feel in your chest. It marks the strong beats. |
| Snare drum | `:sn_dolf` | A sharp crack. It often answers the kick. |
| Hi-hat | `:drum_cymbal_closed` | A short tick. It fills the gaps and keeps things moving. |

--- /collapse ---

--- task ---

Try some other percussion sounds. Change one of the samples to `:drum_snare_soft`, `:drum_cowbell`, `:perc_snap` or `:drum_tom_mid_hard`.

**Tip:** Start typing a sample name, such as `sample :dru`, and Sonic Pi shows a list of matching sounds. Click on **Play** in the list to hear one before you choose it.

--- /task ---
