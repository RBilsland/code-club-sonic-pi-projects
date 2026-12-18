## Remix it

Your band has its sound effects. Pick any of these challenges, or invent your own.

--- challenge ---

--- task ---

**The band's signature jingle.** Every band needs a sound people remember. Use a `start` variable and three to five jumps to make yours. Share it with a friend. Can they sing it back?

--- /task ---

--- task ---

**Ding-dong doorbell.** A doorbell often plays a high note, then a lower one. Use `start` and a jump down, such as `start - 4`, to make the band's rehearsal room doorbell.

--- /task ---

--- task ---

**Siren voices.** Add `use_synth :square` or `use_synth :saw` on the line above your siren. Which sounds most like a real siren?

--- /task ---

--- task ---

**Super creepy climb.** This loop changes the number in the box every time it repeats. Try it, then make it climb for longer:

--- code ---
---
language: sonic-pi
line_numbers: true
---
note = 60
8.times do
  play note
  sleep 0.25
  note = note + 1
end
--- /code ---

--- /task ---

--- task ---

**Spaceship warning.** Use a jump of 6 and a fast loop, such as `10.times do` with `sleep 0.1`, to make a spaceship alarm.

--- /task ---

--- /challenge ---

--- collapse ---
---
title: Completed project
---

You can listen to and change a [completed version of this project](https://sonic-pi.net/code.html#code=2AABlBAADQwlbitc2qPNFOaQYeaPdOpPCrxwH2ew5tniRJm2aWLvPk1qmpo82JPwgY1IPqf-atXq_jrBjDu6ZQ_LPR1tkwSQZmIBg8SxCVkImwcvNj4gYiQJTCzOUYT3wec6yvxmijzlE6vO6E1Xm80V_luX41W4MT620Tiy6uCsqcyt8fIq_BSaAl93iddnAKg){:target="_blank"}.

--- /collapse ---
