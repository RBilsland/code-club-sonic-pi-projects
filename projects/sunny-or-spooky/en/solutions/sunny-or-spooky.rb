# Sunny or Spooky? Two moods from one robot
# Press Run to hear a sunny tune, then a spooky one

# Sunny: notes from the major scale
use_synth :pluck
notes = scale(:C4, :major)
16.times do
  play notes.choose
  sleep 0.25
end
sleep 1

# Spooky: notes from the minor scale
use_synth :hollow
notes = scale(:C3, :minor)
12.times do
  play notes.choose
  sleep 0.5
end
