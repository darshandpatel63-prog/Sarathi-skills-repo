#!/usr/bin/env python3
"""Cinematic motion graphics with synced music and effects. Needs Pillow, numpy, FFmpeg.
usage: cinematic.py spec.json out.mp4 [--scale 0.5]
Scene types: hero(kicker,title,sub) cards(title,items:[[head,text]]) ring(title,value,percent,label) outro(title,button)."""
import argparse, json, math, os, subprocess, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PALETTES = {'aurora': ((6, 8, 22), (112, 60, 255), (0, 210, 255), (255, 70, 170)),
            'ember': ((18, 6, 6), (255, 90, 40), (255, 190, 60), (190, 30, 110)),
            'emerald': ((3, 16, 14), (0, 190, 130), (120, 255, 200), (30, 110, 255))}
RATE = 44100
clamp = lambda x: max(0.0, min(1.0, x))
out_cubic = lambda x: 1 - (1 - clamp(x)) ** 3
def spring(x):
    x = clamp(x); return 1 - math.exp(-6 * x) * math.cos(9 * x) if x < 1 else 1.0

class Stage:
    def __init__(self, spec, scale):
        self.w, self.h = [int(v * scale) // 2 * 2 for v in spec.get('size', [1080, 1920])]
        self.u = min(self.w, self.h) / 1080
        self.bg, self.c1, self.c2, self.c3 = PALETTES[spec.get('palette', 'aurora')]
        self.path = spec.get('font') or 'DejaVuSans-Bold.ttf'
        self.cache = {}
        rng = np.random.default_rng(3); self.dots = rng.random((90, 4))
        y, x = np.mgrid[0:96, 0:54]; self.grid = (x / 54, y / 96)
        vy, vx = np.mgrid[-1:1:self.h * 1j, -1:1:self.w * 1j]
        self.vignette = Image.fromarray((np.clip((vx ** 2 + vy ** 2) - .35, 0, 1) * 150).astype('uint8'))
    def font(self, px):
        key = max(8, int(px * self.u))
        if key not in self.cache: self.cache[key] = ImageFont.truetype(self.path, key)
        return self.cache[key]
    def background(self, t):
        x, y = self.grid; img = np.zeros((96, 54, 3)) + self.bg
        for i, col in enumerate((self.c1, self.c2, self.c3)):
            cx = .5 + .42 * math.sin(t * (.35 + .11 * i) + i * 2.1); cy = .5 + .4 * math.cos(t * (.27 + .09 * i) + i)
            glow = np.exp(-(((x - cx) * .8) ** 2 + ((y - cy) * 1.4) ** 2) / .06)[..., None]
            img += (np.array(col) - img) * glow * .55
        out = Image.fromarray(img.astype('uint8')).resize((self.w, self.h), Image.BICUBIC).convert('RGBA')
        layer = Image.new('RGBA', out.size); d = ImageDraw.Draw(layer)
        for px, py, size, speed in self.dots:
            yy = ((py - t * (.015 + .05 * speed)) % 1) * self.h; r = (1 + 4 * size) * self.u
            xx = px * self.w + math.sin(t + py * 9) * 20 * self.u
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 255, 255, int(40 + 130 * speed)))
        out.alpha_composite(layer); return out

    def sprite(self, text, px, gradient=False, color=(255, 255, 255)):
        font = self.font(px); l, t, r, b = font.getbbox(text)
        if r - l > self.w * .88:
            return self.sprite(text, px * self.w * .87 / (r - l), gradient, color)
        pad = int(40 * self.u); size = (r - l + pad * 2, b - t + pad * 2)
        mask = Image.new('L', size); ImageDraw.Draw(mask).text((pad - l, pad - t), text, font=font, fill=255)
        if gradient:
            ramp = np.linspace(0, 1, size[0])[None, :, None]
            a, z = np.array(self.c2), np.array(self.c3)
            fill = Image.fromarray(np.repeat(a * (1 - ramp) + z * ramp, size[1], 0).astype('uint8')).convert('RGBA')
        else: fill = Image.new('RGBA', size, color + (255,))
        fill.putalpha(mask)
        if gradient:
            halo = fill.copy().filter(ImageFilter.GaussianBlur(14 * self.u)); halo.alpha_composite(fill); return halo
        return fill
    def put(self, img, sp, cx, cy, alpha=1.0, scale=1.0):
        if alpha <= 0.01 or scale <= 0.01: return
        if abs(scale - 1) > .004: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BICUBIC)
        if alpha < .99:
            sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v: int(v * alpha)))
        layer = Image.new('RGBA', img.size); layer.paste(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2))); img.alpha_composite(layer)
    def letters(self, img, text, px, cy, t, gradient=True):
        whole = self.sprite(text, px, gradient); left = self.w / 2 - whole.width / 2; pad = 40 * self.u
        font = self.font(px)
        ratio = min(1, self.w * .87 / max(1, font.getlength(text)))
        edges = [0] + [int(pad + font.getlength(text[:i]) * ratio) for i in range(1, len(text))] + [whole.width]
        for i in range(len(text)):
            p = spring((t - i * .05) / .8)
            if t <= i * .05 or edges[i + 1] <= edges[i]: continue
            piece = whole.crop((edges[i], 0, edges[i + 1], whole.height))
            self.put(img, piece, left + (edges[i] + edges[i + 1]) / 2, cy + (1 - p) * 140 * self.u, clamp((t - i * .05) / .25))
    def glass(self, img, box, alpha):
        box = [int(v) for v in box]; x0, y0, x1, y1 = box; size = (x1 - x0, y1 - y0)
        under = img.crop(box).filter(ImageFilter.GaussianBlur(18 * self.u))
        under.alpha_composite(Image.new('RGBA', size, (255, 255, 255, 30)))
        mask = Image.new('L', size); ImageDraw.Draw(mask).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], 36 * self.u, fill=int(255 * alpha))
        img.paste(under, (x0, y0), mask)
        layer = Image.new('RGBA', img.size)
        ImageDraw.Draw(layer).rounded_rectangle(box, 36 * self.u, outline=(255, 255, 255, int(90 * alpha)), width=max(1, int(2 * self.u)))
        img.alpha_composite(layer)

def hero(s, img, sc, t):
    h, u = s.h, s.u
    s.put(img, s.sprite(sc.get('kicker', ''), 38, color=(190, 215, 255)), s.w / 2, h * .37, out_cubic(t / .5))
    s.letters(img, sc['title'], 150, h * .46, t - .25)
    half = s.w * .3 * out_cubic((t - 1.0) / .6)
    if half > 2: ImageDraw.Draw(img).rounded_rectangle([s.w / 2 - half, h * .53, s.w / 2 + half, h * .53 + 7 * u], 4 * u, fill=s.c2)
    p = out_cubic((t - 1.2) / .6); s.put(img, s.sprite(sc.get('sub', ''), 46), s.w / 2, h * .58 + (1 - p) * 40 * u, p)

def cards(s, img, sc, t):
    s.letters(img, sc['title'], 82, s.h * .17, t, False)
    for i, (head, text) in enumerate(sc['items']):
        local = t - .45 - i * .45; p = spring(local / .9)
        if local <= 0: continue
        cy = s.h * (.34 + .19 * i); x0 = s.w * .08 + (1 - p) * s.w * (1 if i % 2 == 0 else -1); ch = s.h * .15
        s.glass(img, [x0, cy - ch / 2, x0 + s.w * .84, cy + ch / 2], clamp(local / .3))
        s.put(img, s.sprite(head, 66, True), x0 + s.w * .42, cy - ch * .17, clamp(local / .3))
        s.put(img, s.sprite(text, 36), x0 + s.w * .42, cy + ch * .23, clamp((local - .2) / .3))

def ring(s, img, sc, t):
    s.letters(img, sc['title'], 80, s.h * .2, t, False)
    p = out_cubic((t - .3) / 1.8); cx, cy, r = s.w / 2, s.h * .48, s.w * .33; width = int(46 * s.u)
    layer = Image.new('RGBA', img.size); d = ImageDraw.Draw(layer); box = [cx - r, cy - r, cx + r, cy + r]
    d.arc(box, 0, 360, fill=(255, 255, 255, 40), width=width)
    d.arc(box, -90, -90 + 360 * sc['percent'] / 100 * p, fill=s.c2 + (255,), width=width)
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(16 * s.u))); img.alpha_composite(layer)
    s.put(img, s.sprite(f"{round(sc['value'] * p)}", 230, True), cx, cy, scale=.8 + .2 * spring(t / 1.2))
    q = out_cubic((t - 1.0) / .6); s.put(img, s.sprite(sc['label'], 54), cx, s.h * .72, q)

def outro(s, img, sc, t):
    cx, cy = s.w / 2, s.h * .47
    for k in range(3):
        phase = (t * .55 + k / 3) % 1; r = s.w * (.12 + .7 * phase)
        layer = Image.new('RGBA', img.size)
        ImageDraw.Draw(layer).ellipse([cx - r, cy - r, cx + r, cy + r], outline=s.c2 + (int(120 * (1 - phase)),), width=max(2, int(5 * s.u)))
        img.alpha_composite(layer)
    s.letters(img, sc['title'], 140, s.h * .42, t)
    local = t - .9
    if local > 0:
        p = spring(local / .9); bw, bh = s.w * .36 * p, s.h * .033 * p; y = s.h * .58
        ImageDraw.Draw(img).rounded_rectangle([cx - bw, y - bh, cx + bw, y + bh], bh, fill=(255, 255, 255))
        s.put(img, s.sprite(sc['button'], 46, color=s.bg), cx, y, clamp(local / .3), p)

SCENES = {'hero': hero, 'cards': cards, 'ring': ring, 'outro': outro}

def soundtrack(spec, total, path):
    n = int(total * RATE); t = np.arange(n) / RATE; rng = np.random.default_rng(5); mix = np.zeros(n)
    chords = [(110, 164.8, 220, 261.6), (87.3, 130.8, 174.6, 220), (130.8, 196, 261.6, 329.6), (98, 146.8, 196, 246.9)]
    for i in range(int(total / 2) + 1):
        a, b = int(i * 2 * RATE), min(n, int((i + 1) * 2 * RATE))
        if a >= n: break
        env = np.sin(np.linspace(0, math.pi, b - a)) ** .5
        mix[a:b] += sum(np.sin(2 * math.pi * f * t[a:b]) for f in chords[i % 4]) * env * .045
    def add(at, sig):
        a = max(0, int(at * RATE)); sig = sig[:max(0, n - a)]; mix[a:a + len(sig)] += sig
    def tone(sec): return np.arange(int(sec * RATE)) / RATE
    for beat in np.arange(0, total, .5):
        x = tone(.22); add(beat, np.sin(2 * math.pi * (48 * x + 3.5 * (1 - np.exp(-22 * x)))) * np.exp(-14 * x) * .35)
        h = tone(.05); add(beat + .25, np.diff(rng.uniform(-1, 1, len(h) + 1)) * np.exp(-90 * h) * .05)
    def whoosh(at):
        x = tone(.7); noise = np.convolve(rng.uniform(-1, 1, len(x)), np.ones(14) / 14, 'same')
        add(at - .35, noise * np.sin(math.pi * x / .7) ** 3 * .9)
    def chime(at, f=880):
        x = tone(.9); add(at, (np.sin(2 * math.pi * f * x) + .5 * np.sin(2 * math.pi * f * 1.5 * x)) * np.exp(-5 * x) * .16)
    start = 0
    for sc in spec['scenes']:
        if start: whoosh(start)
        if sc['type'] == 'cards':
            for i in range(len(sc['items'])): chime(start + .55 + i * .45, 660 * (1.25 ** i))
        else: chime(start + (1.0 if sc['type'] != 'ring' else 2.0))
        start += sc['seconds']
    fade = np.minimum(1, np.minimum(t / .05, (total - t) / .8))
    data = (np.tanh(mix * 1.2) * fade * 32000).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(data.tobytes())

def render(spec, out, scale=1.0, fps=30):
    s = Stage(spec, scale); scenes = spec['scenes']; total = sum(x['seconds'] for x in scenes)
    with tempfile.TemporaryDirectory() as tmp:
        audio = os.path.join(tmp, 'a.wav'); soundtrack(spec, total, audio)
        proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{s.w}x{s.h}', '-r', str(fps), '-i', '-', '-i', audio,
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', out], stdin=subprocess.PIPE)
        clock = 0.0
        for idx, sc in enumerate(scenes):
            for i in range(int(sc['seconds'] * fps)):
                t = i / fps; img = s.background(clock + t); layer = img.copy(); SCENES[sc['type']](s, layer, sc, t)
                leave = clamp((t - sc['seconds'] + .25) / .25) if idx < len(scenes) - 1 else 0
                enter = 1 - out_cubic(t / .35) if idx else 0
                zoom = 1 + .025 * t / sc['seconds'] + .25 * leave ** 2 + .12 * enter
                cw, ch = s.w / zoom, s.h / zoom
                layer = layer.resize((s.w, s.h), Image.BILINEAR, box=((s.w - cw) / 2, (s.h - ch) / 2, (s.w + cw) / 2, (s.h + ch) / 2))
                frame = layer.convert('RGB')
                flash = max(leave ** 3, enter ** 3) * .7
                if flash > .01: frame = Image.blend(frame, Image.new('RGB', frame.size, s.c2), flash)
                frame.paste((0, 0, 0), (0, 0), s.vignette)
                proc.stdin.write(frame.tobytes())
            clock += sc['seconds']
        proc.stdin.close()
        if proc.wait(): raise SystemExit('FFmpeg failed')
    return total

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('spec'); ap.add_argument('out'); ap.add_argument('--scale', type=float, default=1.0)
    a = ap.parse_args()
    with open(a.spec, encoding='utf-8') as f: print(render(json.load(f), a.out, a.scale), 'seconds rendered')
