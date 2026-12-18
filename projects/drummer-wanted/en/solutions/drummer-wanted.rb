# Drummer Wanted idea: rock beat
# Press Run to hear it, and Stop to stop it

use_bpm 100

live_loop :hihat do
  sample :drum_cymbal_closed if "xxxxxxxx".ring.tick == "x"
  sleep 0.5
end

live_loop :kick do
  sample :bd_haus if "x---x---".ring.tick == "x"
  sleep 0.5
end

live_loop :snare do
  sample :sn_dolf if "--x---x-".ring.tick == "x"
  sleep 0.5
end
