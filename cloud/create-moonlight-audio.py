#!/usr/bin/env python3
"""Create an original, royalty-free 60s moonlit ambience bed using Python stdlib."""
import math
import random
import struct
import sys
import wave

OUT = sys.argv[1] if len(sys.argv) > 1 else "projects/demos/renders/moonlight-ambience.wav"
SR = 44100
DURATION = 60
random.seed(240612)

# Gentle D-minor / Bb / F / C pad progression, slow and unobtrusive.
chords = [
    ([146.83, 174.61, 220.00, 293.66], 0, 15),
    ([116.54, 146.83, 174.61, 233.08], 15, 30),
    ([130.81, 174.61, 196.00, 261.63], 30, 45),
    ([130.81, 164.81, 196.00, 261.63], 45, 60),
]
# A sparse pentatonic bell motif, kept very soft.
bells = [(7.5, 587.33), (18.0, 698.46), (29.0, 783.99),
         (40.5, 698.46), (51.0, 587.33), (56.5, 523.25)]

def smooth_pulse(t, start, length):
    x = (t - start) / length
    if x <= 0 or x >= 1:
        return 0.0
    return math.sin(math.pi * x) ** 2

with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    chunk = bytearray()
    for i in range(SR * DURATION):
        t = i / SR
        pad = 0.0
        for notes, a, b in chords:
            if a <= t < b:
                fade = min(1.0, (t-a)/3.0, (b-t)/4.0)
                for j, hz in enumerate(notes):
                    phase = 2 * math.pi * hz * t
                    pad += (math.sin(phase) + 0.22 * math.sin(phase*2)) * (0.018 / (j+1)) * max(0, fade)
        # Gentle airy night breeze: quiet, slowly moving filtered-noise approximation.
        breeze = (random.random() * 2 - 1) * (0.006 + 0.003 * math.sin(t * 0.22))
        # Distant crickets: short, delicate chirps, not a loud continuous buzz.
        cricket_env = 0.0
        for base in (3.0, 13.5, 24.0, 36.5, 48.0, 57.0):
            cricket_env += smooth_pulse(t, base, 1.5)
        cricket = 0.007 * cricket_env * math.sin(2 * math.pi * (4200 + 90*math.sin(t*2)) * t)
        # Soft bell/chime tails.
        chime = 0.0
        for start, hz in bells:
            dt = t - start
            if 0 <= dt < 3.5:
                chime += 0.035 * math.exp(-dt*1.45) * math.sin(2*math.pi*hz*dt)
                chime += 0.009 * math.exp(-dt*1.8) * math.sin(2*math.pi*hz*2.01*dt)
        # A pair of gentle footsteps on soft grass every ~5 seconds after the characters settle.
        steps = 0.0
        for base in (11.0, 16.0, 21.0, 26.0, 31.0, 36.0, 41.0, 46.0, 51.0, 56.0):
            for offset in (0.0, 0.62):
                dt = t - (base + offset)
                if 0 <= dt < 0.24:
                    env = math.exp(-dt * 19.0)
                    soft_grit = (random.random()*2-1) * 0.035 * env
                    low_thump = 0.045 * env * math.sin(2*math.pi*72*dt)
                    steps += soft_grit + low_thump
        fade_in = min(1.0, t / 2.5)
        fade_out = min(1.0, (DURATION-t) / 3.0)
        mono = (pad + breeze + cricket + chime + steps) * max(0, min(fade_in, fade_out))
        mono = max(-0.92, min(0.92, mono))
        # Tiny stereo spread for a calm, spacious feel.
        left = int(mono * 32767)
        right = int((mono * 0.97 + 0.0015 * math.sin(2*math.pi*0.17*t)) * 32767)
        chunk.extend(struct.pack("<hh", left, right))
        if len(chunk) >= 65536:
            w.writeframesraw(chunk)
            chunk.clear()
    if chunk:
        w.writeframesraw(chunk)
print(f"Created original 60-second ambience: {OUT}")
