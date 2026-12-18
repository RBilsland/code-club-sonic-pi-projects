--- question ---
---
legend: Question 2 of 3
---
What do you hear when this code runs?

```sonic-pi
play chord(:A3, :minor)
```

--- choices ---

- ( ) One note, A
  --- feedback ---
  `chord` makes a list of notes, not just one. How many notes are in a chord like this?
  --- /feedback ---

- (x) Three notes at once, making a spooky chord
  --- feedback ---
  Correct! `chord(:A3, :minor)` builds a three-note stack starting on A, and `:minor` makes it spooky.
  --- /feedback ---

- ( ) Three notes, one after another
  --- feedback ---
  `play` plays all the notes in the list at the same time. Which command from this project plays them one after another?
  --- /feedback ---

--- /choices ---
--- /question ---
