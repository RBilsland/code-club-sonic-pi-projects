## Remix it

Your band has a keyboard player. Pick any of these challenges, or invent your own.

--- challenge ---

--- task ---

**Singer and keyboard together.** The robot singer from Sunny or Spooky? can sing along. Each time round the loop, play a chord, then four random notes from the sunny ladder over the top:

--- code ---
---
language: sonic-pi
line_numbers: true
---
chords = [chord(:C4, :major), chord(:G3, :major), chord(:A3, :minor), chord(:F3, :major)]
notes = scale(:C5, :major)
8.times do
  play chords.tick, release: 1
  4.times do
    play notes.choose
    sleep 0.25
  end
end
--- /code ---

--- /task ---

--- task ---

**A spooky journey.** Build a journey from the spooky ladder that starts on A. Try `chord(:A3, :minor)`, `chord(:D4, :minor)`, `chord(:F3, :major)` and `chord(:E3, :major)`. Which order sounds most like a haunted castle?

--- /task ---

--- task ---

**Dreamy chords.** Add a fourth note to each chord by changing `:major` to `:major7` and `:minor` to `:minor7`. How does it change the mood?

--- /task ---

--- task ---

**Your own style.** Mix two of the styles from the last step. For example, play a broken chord and then the whole chord, or bounce the first two chords and hold the last two.

--- /task ---

--- task ---

**Different speeds.** Make the journey faster or slower by changing the `sleep` numbers. Does it change the feeling as much as changing the chords?

--- /task ---

--- /challenge ---

--- collapse ---
---
title: Completed project
---

You can listen to and change a [completed version of this project](https://sonic-pi.net/code.html#code=2AABdAgB4lWlwb5VvQc5GXbuEIDPgFfzF7V6tS1KpXvzJy8BbPsXRlWQesWObbzernRy2HKW51RvAx2GYWBMyj5YOq4GV7fytRrl_QKT6ivI){:target="_blank"}. Remember, your version should sound like your own choices.

--- /collapse ---
