# Keyboard Player idea: bouncy summer song
# Press Run to hear it

use_synth :pluck
chords = [chord(:F3, :major), chord(:G3, :major), chord(:C4, :major), chord(:C4, :major)]
8.times do
  this_chord = chords.tick
  play this_chord
  sleep 0.5
  play this_chord
  sleep 0.5
end
