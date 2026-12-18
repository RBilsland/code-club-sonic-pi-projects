## Add some atmosphere

<div style="display: flex; flex-wrap: wrap">
<div style="flex-basis: 200px; flex-grow: 1; margin-right: 15px;">
Concert halls and caves make sounds echo and ring. Sonic Pi can add these effects to any part of your band.
</div>
<div>

![The robot singer standing in a huge cave, with its notes bouncing off the walls as echoes.](images/gig-effects.png){:width="300px"}

</div>
</div>

--- task ---

Choose a part of your band to add an effect to. Put `with_fx` around its whole `live_loop`, and `end` after it:

--- code ---
---
language: sonic-pi
line_numbers: false
---
with_fx :reverb, room: 0.8 do
  live_loop :singer, sync: :kick do
    use_synth :pluck
    play scale(:C5, :major_pentatonic).choose
    sleep 0.5
  end
end
--- /code ---

--- /task ---

--- task ---

**Test:** Click on **Run**. Does that part sound like it is in a big hall?

--- /task ---

<p style="border-left: solid; border-width:10px; border-color: #0faeb0; background-color: aliceblue; padding: 10px;">
<span style="color: #0faeb0">**Effect**</span> changes the sound of everything inside it. Musicians and sound engineers use effects to give music a sense of space and atmosphere.
</p>

--- task ---

Try other effects. Click on **Run** after each change:

| Effect | What it does |
|---|---|
| `with_fx :reverb, room: 0.8 do` | Sounds like a big hall |
| `with_fx :echo, phase: 0.75 do` | Repeats each sound, getting quieter |
| `with_fx :distortion do` | Makes it crunchy and loud, like a rock guitar |
| `with_fx :flanger do` | Makes it swoosh like a jet plane |

Keep the effect that suits your mood best.

--- /task ---
