--- question ---
---
legend: Question 2 of 3
---
This loop goes round every half a beat (`sleep 0.5`), so each character in the drum grid lasts **half a beat**. When does the kick drum play?

```sonic-pi
live_loop :kick do
  sample :bd_haus if "x---x---".ring.tick == "x"
  sleep 0.5
end
```

It helps to count along under the pattern. Every two characters make one beat:

```
pattern:  x   -   -   -   x   -   -   -
count:    1  and  2  and  3  and  4  and
```

--- choices ---

- ( ) On every beat
  --- feedback ---
  Look at the count under the pattern. Each pair of characters makes one beat. Which pairs start with an `x`?
  --- /feedback ---

- ( ) On beats 1 and 5
  --- feedback ---
  The second `x` is the 5th character, but not the 5th beat. Each character is only half a beat, so count "1, and, 2, and, 3". Which beat does the second `x` land on?
  --- /feedback ---

- (x) On beats 1 and 3
  --- feedback ---
  Correct! Each pair of characters makes one beat. The first `x` starts beat 1, and the second `x` starts beat 3.
  --- /feedback ---

- ( ) Only once, at the very start
  --- feedback ---
  There are two `x` in the pattern, and a `live_loop` keeps repeating it.
  --- /feedback ---

--- /choices ---
--- /question ---
