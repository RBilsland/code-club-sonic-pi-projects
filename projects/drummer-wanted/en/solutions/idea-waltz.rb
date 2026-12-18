# Drummer Wanted idea: waltz, counting in threes
# Press Run to hear it, and Stop to stop it

use_bpm 90

live_loop :kick do
  sample :bd_haus if "x-----".ring.tick == "x"
  sleep 0.5
end

live_loop :hihat do
  sample :drum_cymbal_closed if "--x-x-".ring.tick == "x"
  sleep 0.5
end
