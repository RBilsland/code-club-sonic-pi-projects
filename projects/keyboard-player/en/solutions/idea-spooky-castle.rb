# Keyboard Player idea: spooky castle
# Press Run to hear it

use_synth :hollow
chords = [chord(:A3, :minor), chord(:F3, :major), chord(:D3, :minor), chord(:E3, :major)]
8.times do
  play_pattern_timed chords.tick, [0.25]
  sleep 0.25
end
play chord(:A3, :minor), release: 3
