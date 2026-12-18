## Remix it

Your robot can now sing with feeling. Pick any of these challenges, or invent your own.

--- challenge ---

--- task ---

**The can't-go-wrong ladder.** Change `:major` to `:major_pentatonic`. This ladder has only five different notes. It is used in music from all over the world and almost any order sounds good. Try `:minor_pentatonic` too.

--- /task ---

--- task ---

**Up and down.** `.tick` plays the notes of a list in order, one each time round a loop. Make the robot climb the spooky ladder, then add a second loop with `scale(:C4, :minor).reverse` to climb back down:

--- code ---
---
language: sonic-pi
line_numbers: true
---
notes = scale(:C4, :minor)
8.times do
  play notes.tick
  sleep 0.25
end
--- /code ---

--- /task ---

--- task ---

**Film score.** Make music for a scene in a film. Sunny for a picnic, spooky for a haunted house, or both: a picnic that turns scary! Think about the ladder, the synth, how high or low it is and how fast it goes.

--- /task ---

--- task ---

**Seed hunt.** Use `use_random_seed` with different numbers. Find a seed that makes a tune you love and share it. Can your friends find a better one?

--- /task ---

--- task ---

**Other ladders.** Sonic Pi knows lots of ladders. Try `:blues_major`, `:chromatic` or `:whole_tone` in place of `:major`. Which one sounds most like a dream?

--- /task ---

--- /challenge ---

--- collapse ---
---
title: Completed project
---

You can listen to and change a [completed version of this project](https://sonic-pi.net/code.html#code=2AACVAwDzQQab3Tn6NE97V6GebHd5oiga-w4yH-c589EGH_wIH1W-HymZXBJg0Z8SlkRNCQq1rUj3IVUuTmCcTxIEEFSt4udamzlN0qef8DwgqW5QLA8HsOBAwZn3Tq0wJxZ_17gOT2CLGPYIGBLCqwTOuPAyTQQ){:target="_blank"}.

--- /collapse ---
