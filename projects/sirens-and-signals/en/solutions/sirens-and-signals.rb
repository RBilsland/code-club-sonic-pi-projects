# Sirens and Signals: the band's sound effects
# Press Run to hear them all

# Nee-naw siren
high = 72
low = high - 5
3.times do
  play high
  sleep 0.5
  play low
  sleep 0.5
end
sleep 1

# Level up!
start = 60
play start
sleep 0.2
play start + 4
sleep 0.2
play start + 7
sleep 0.2
play start + 12
sleep 1.5

# Game over
start = 67
play start
sleep 0.5
play start - 1
sleep 0.5
play start - 2
sleep 0.5
play start - 3
sleep 1.5
