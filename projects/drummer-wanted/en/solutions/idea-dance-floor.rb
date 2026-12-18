# Drummer Wanted idea: dance floor
# Press Run to hear it, and Stop to stop it

use_bpm 124

live_loop :kick do
  sample :bd_haus if "x-x-x-x-".ring.tick == "x"
  sleep 0.5
end

live_loop :hihat do
  sample :drum_cymbal_closed if "-x-x-x-x".ring.tick == "x"
  sleep 0.5
end

live_loop :clap do
  sample :drum_snare_soft if "--x---x-".ring.tick == "x"
  sleep 0.5
end
