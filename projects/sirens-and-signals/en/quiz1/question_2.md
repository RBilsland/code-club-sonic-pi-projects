--- question ---
---
legend: Question 2 of 3
---
What does the second note sound like?

```sonic-pi
start = 60
play start
sleep 0.5
play start + 12
```

--- choices ---

- ( ) A very low note, because it plays note 12
  --- feedback ---
  `start + 12` adds 12 to whatever is in the `start` box. What is 60 + 12?
  --- /feedback ---

- (x) The same letter, one octave higher
  --- feedback ---
  Correct! 60 + 12 is 72. A jump of 12 always lands on the same letter, one octave higher.
  --- /feedback ---

- ( ) Exactly the same note as the first one
  --- feedback ---
  Adding 12 changes the note. Try the code and listen carefully.
  --- /feedback ---

--- /choices ---
--- /question ---
