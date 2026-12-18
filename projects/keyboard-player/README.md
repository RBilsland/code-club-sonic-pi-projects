# Keyboard Player

Project 4 of 6 in the **Start a Band** path: a browser-based Sonic Pi path for Code Club (ages 9 to 13). This is the first of the two Design projects, so learners make more of their own choices.

## Hidden learning
- Chords as notes played together; triads built from + 4 and + 7 (major) or + 3 and + 7 (minor)
- Triads as "take a rung, skip a rung" on a scale, linking back to Sunny or Spooky?
- The six chords that fit in C major: C, F, G, A minor, D minor, E minor
- Chord progressions, including the four chords heard in lots of pop songs
- Home and tension: ending on C sounds finished, ending on G sounds like a question
- Accompaniment styles: block chords, sustained chords, repeated chords and broken chords
- Challenge: seventh chords, a minor key progression, and a melody over chords

## Coding learning
- Playing a list of notes at once (`play [60, 64, 67]`)
- `chord` returning a list
- A list of lists, and stepping through it with `.tick` in a loop
- Opts such as `release:`
- Storing the current chord in a variable to use it twice
- Challenge: a loop inside a loop

## Design choices for learners
- Step 1 "Get ideas": three contrasting examples
- Step 5: learners choose their own four chords from six chord cards
- Step 7: learners choose at least two of four style options

## Links used
- Pop anthem (step 1 demo and step 9 completed project): share link of `en/solutions/keyboard-player.rb`
- Spooky castle (step 1): share link of `en/solutions/idea-spooky-castle.rb`
- Bouncy summer song (step 1): share link of `en/solutions/idea-bouncy-summer-song.rb`
- Starter (step 2): https://sonic-pi.net/code.html#code=2AAAtAQAglTrg4An8EjiNWmZP71FdNsc1BDnE2UET_x4JvuOZOSDCIIhW

Always send learners to a share link, never to plain https://sonic-pi.net/code.html, so they land on a clean buffer. If you change one of the example files, make a new link with **Save and Share > Copy link** and replace it in step 1 (and step 9 for the pop anthem).

## Before publishing
- Create the images listed in `en/images/IMAGES-TO-CREATE.md`.
- Test every step in Chrome, Edge, Firefox and Safari, including on a tablet.
- Set `listed: true` in `meta.yml` once tested.
