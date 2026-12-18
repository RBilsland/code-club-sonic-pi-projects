--- question ---
---
legend: Question 2 of 3
---
What does `sync: :kick` do in this code?

```sonic-pi
live_loop :keys, sync: :kick do
  play chord(:C4, :major)
  sleep 2
end
```

--- choices ---

- ( ) It plays a kick drum with every chord
  --- feedback ---
  There is no `sample` in this loop, so it does not play any drums. What could the word "sync" mean?
  --- /feedback ---

- (x) It waits for the kick loop, then starts in time with it
  --- feedback ---
  Correct! `sync` keeps your band members starting together, so they stay in time.
  --- /feedback ---

- ( ) It makes the chords play faster
  --- feedback ---
  Speed is set by `use_bpm` and the `sleep` numbers. Think about what "sync" is short for.
  --- /feedback ---

--- /choices ---
--- /question ---
