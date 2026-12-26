#!/usr/bin/env python3
"""Synthesize original sound effects as WAV. usage: sfx.py whoosh|pop|ding|riser|hit out.wav"""
import math, random, struct, sys, wave
R = 44100
def make(kind):
    rnd = random.Random(7); n = int(R * {'whoosh': .6, 'pop': .12, 'ding': 1.2, 'riser': 1.5, 'hit': .5}[kind])
    out, low, phase = [], 0.0, 0.0
    for i in range(n):
        t, p = i / R, i / n
        if kind == 'whoosh':
            low += (rnd.uniform(-1, 1) - low) * (.02 + .25 * math.sin(math.pi * p)); v = low * 2 * math.sin(math.pi * p) ** 2
        elif kind == 'pop':
            phase += 2 * math.pi * (900 - 600 * p) / R; v = math.sin(phase) * (1 - p) ** 2
        elif kind == 'ding':
            v = (math.sin(2 * math.pi * 1320 * t) + .4 * math.sin(2 * math.pi * 2640 * t)) * math.exp(-4 * t) * .7
        elif kind == 'riser':
            phase += 2 * math.pi * (120 + 1100 * p * p) / R; v = (math.sin(phase) + .3 * rnd.uniform(-1, 1)) * p * .7 * min(1, (1 - p) * 30)
        else:
            phase += 2 * math.pi * (120 - 80 * p) / R; v = (math.sin(phase) + rnd.uniform(-1, 1) * math.exp(-40 * t)) * math.exp(-8 * t)
        out.append(max(-1, min(1, v * .8 * min(1, i / 60))))
    return out
if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    with wave.open(sys.argv[2], 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
        w.writeframes(b''.join(struct.pack('<h', int(s * 32767)) for s in make(sys.argv[1])))
