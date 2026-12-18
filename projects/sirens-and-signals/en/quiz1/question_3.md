--- question ---
---
legend: Question 3 of 3
---
How many times does this siren go "nee-naw"?

```sonic-pi
4.times do
  play 72
  sleep 0.5
  play 67
  sleep 0.5
end
```

--- choices ---

- ( ) Once
  --- feedback ---
  Look at the number before `.times`. It tells the loop how many times to repeat.
  --- /feedback ---

- (x) Four times
  --- feedback ---
  Correct! `4.times do` repeats everything between `do` and `end` four times.
  --- /feedback ---

- ( ) Eight times
  --- feedback ---
  The loop plays eight notes, but each "nee-naw" uses two of them. How many nee-naws is that?
  --- /feedback ---

--- /choices ---
--- /question ---
