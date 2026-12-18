--- question ---
---
legend: Question 3 of 3
---
This code picks notes at random. Why does the tune still sound good?

```sonic-pi
notes = scale(:C4, :major)
16.times do
  play notes.choose
  sleep 0.25
end
```

--- choices ---

- ( ) Sonic Pi checks each note and skips the bad ones
  --- feedback ---
  Sonic Pi plays every note it picks. Think about which notes it can pick from.
  --- /feedback ---

- ( ) Because the loop repeats 16 times
  --- feedback ---
  The loop decides how many notes play, not which ones. Look at the `notes` list.
  --- /feedback ---

- (x) All the notes come from the same ladder
  --- feedback ---
  Correct! Notes from the same scale fit together, so any order sounds like it belongs.
  --- /feedback ---

--- /choices ---
--- /question ---
