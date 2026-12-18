## Remix it

Your band has a drummer. Pick any of these challenges, or invent your own.

--- challenge ---

--- task ---

**Longer patterns.** A pattern does not have to be 8 characters. Try a 16 character kick pattern, such as `"x---x---x---x-x-"`, to add an extra kick at the end of every other bar.

--- /task ---

--- task ---

**More drums.** Add a fourth `live_loop` for another sound, such as `:drum_cowbell` or `:drum_cymbal_open`. Give it its own name and its own pattern.

--- /task ---

--- task ---

**Loud and soft.** Add `amp:` to make a drum louder or softer, for example `sample :drum_cymbal_closed, amp: 0.5 if "xxxxxxxx".ring.tick == "x"`. Drummers often play the hi-hat quietly so it does not drown out the snare.

--- /task ---

--- task ---

**Bring in the keyboard player.** Add your chord journey from Keyboard Player in its own `live_loop`. Make sure each time round the loop lasts a whole number of bars, so it stays in time with the drums:

--- code ---
---
language: sonic-pi
line_numbers: true
---
live_loop :keys do
  play chord(:C4, :major), release: 2
  sleep 2
  play chord(:G3, :major), release: 2
  sleep 2
end
--- /code ---

--- /task ---

--- task ---

**Odd one out.** Try counting in fives with a 10 character pattern, such as `"x-----x---"` for the kick. It sounds unusual. Can you still tap along?

--- /task ---

--- /challenge ---

--- collapse ---
---
title: Completed project
---

You can listen to and change a [completed version of this project](https://sonic-pi.net/code.html#code=2AACdAgBYlURXOpVvIMbgJHgZ_PRqqkXIdAIk1pzQunzuf1rB9t0a4hMNqCPf0OTXgbGxaRwnzHe4jLaH_AEnfpf6H0ss5UnAM9Qnvv6X_1z1dqK0wzGldg){:target="_blank"}. Remember, your version should sound like your own choices.

--- /collapse ---
