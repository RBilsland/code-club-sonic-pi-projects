## Play it your way

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Every keyboard player has a style. Some hold long, smooth chords. Some bounce. Some play one note at a time. Choose the style for your keyboard player.
</div>
<div>

![Three robot keyboard players: one holding keys down calmly, one bouncing, one playing single notes one after another.](images/keyboard-styles.png){:width="300px"}

</div>
</div>

--- task ---

Choose **at least two** of the style options below. Try each one in your code, click on **Run** and keep the ones you like.

--- /task ---

### Option 1: choose an instrument

Add a `use_synth` line above your list. Try `:piano`, `:pluck`, `:hollow`, `:pretty_bell` or `:dsaw`.

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 4
line_highlights: 4
---
use_synth :piano
chords = [chord(:C4, :major), chord(:G3, :major), chord(:A3, :minor), chord(:F3, :major)]
--- /code ---

### Option 2: long, smooth chords

Add `release:` after the chord to make each one ring for longer:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 7
line_highlights: 7
---
  play chords.tick, release: 1.5
--- /code ---

### Option 3: bouncy chords

Store the chord in a variable, then play it twice with shorter sleeps:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 6
line_highlights: 7-11
---
8.times do
  this_chord = chords.tick
  play this_chord
  sleep 0.5
  play this_chord
  sleep 0.5
end
--- /code ---

### Option 4: one note at a time

Play the notes of each chord one after another instead of all at once. Musicians call this a **broken chord**:

--- code ---
---
language: sonic-pi
line_numbers: true
line_number_start: 6
line_highlights: 7-8
---
8.times do
  play_pattern_timed chords.tick, [0.25]
  sleep 0.25
end
--- /code ---

--- collapse ---
---
title: Why does option 4 use sleep 0.25?
---

`play_pattern_timed` plays three notes with 0.25 between each, which takes 0.75. Adding `sleep 0.25` makes each chord last 1 in total, so the journey keeps the same speed.

--- /collapse ---

--- task ---

**Test:** Click on **Run**. Does your keyboard player sound the way you want? Keep changing things until you are happy.

--- /task ---

--- task ---

Share your keyboard player. Click on the **Save and Share** button, then click on **Copy link** or **QR code**.

--- /task ---
