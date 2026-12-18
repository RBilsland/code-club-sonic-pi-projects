# The Big Gig: the Robot Band live on stage
# Press Run to hear the whole band, and Stop to stop it

use_bpm 100

# Drummer
live_loop :kick do
  sample :bd_haus if "x---x---".ring.tick == "x"
  sleep 0.5
end

live_loop :snare, sync: :kick do
  sample :sn_dolf if "--x---x-".ring.tick == "x"
  sleep 0.5
end

live_loop :hihat, sync: :kick do
  sample :drum_cymbal_closed, amp: 0.6 if "xxxxxxxx".ring.tick == "x"
  sleep 0.5
end

# Keyboard player
live_loop :keys, sync: :kick do
  use_synth :piano
  chords = [chord(:C4, :major), chord(:G3, :major), chord(:A3, :minor), chord(:F3, :major)]
  play chords.tick, release: 2
  sleep 2
end

# Singer
with_fx :echo, phase: 0.75, mix: 0.3 do
  live_loop :singer, sync: :kick do
    use_synth :pluck
    play scale(:C5, :major_pentatonic).choose
    sleep 0.5
  end
end
