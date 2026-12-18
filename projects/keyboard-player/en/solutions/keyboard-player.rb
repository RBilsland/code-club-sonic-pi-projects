# Keyboard Player idea: pop anthem
# Press Run to hear it

use_synth :piano
chords = [chord(:C4, :major), chord(:G3, :major), chord(:A3, :minor), chord(:F3, :major)]
8.times do
  play chords.tick, release: 1.5
  sleep 1
end
play chord(:C4, :major), release: 3
