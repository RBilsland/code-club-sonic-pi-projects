--- question ---
---
legend: Question 2 of 3
---
Each character in this drum grid lasts half a beat. When does the kick drum play?

```sonic-pi
live_loop :kick do
  sample :bd_haus if "x---x---".ring.tick == "x"
  sleep 0.5
end
```

--- choices ---

- ( ) On every beat
  --- feedback ---
  Count the characters. Each pair of characters is one beat. How many `x` are there in the four beats?
  --- /feedback ---

- (x) On beats 1 and 3
  --- feedback ---
  Correct! The first `x` is at the start of beat 1, and the second `x` is at the start of beat 3.
  --- /feedback ---

- ( ) Only once, at the very start
  --- feedback ---
  There are two `x` in the pattern, and a `live_loop` keeps repeating it.
  --- /feedback ---

--- /choices ---
--- /question ---
