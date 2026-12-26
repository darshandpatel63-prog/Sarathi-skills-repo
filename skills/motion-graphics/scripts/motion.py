#!/usr/bin/env python3
"""Render motion graphics to MP4. Needs Pillow and FFmpeg.
usage: motion.py spec.json out.mp4
spec: {"size":[1080,1920],"fps":30,"theme":"midnight","font":null,"scenes":[{"type":"title","text":"...","sub":"...","seconds":3}]}
Scene types: title, lower_third, kinetic, bars, counter. Complex scripts need a suitable font and Pillow with libraqm."""
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

THEMES = {'midnight': ((9, 12, 28), (32, 20, 70), (120, 200, 255), (255, 255, 255)),
          'sunrise': ((60, 16, 32), (200, 80, 40), (255, 214, 102), (255, 250, 240)),
          'paper': ((244, 241, 234), (226, 232, 240), (20, 90, 200), (20, 24, 36))}

def ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def back(t):
    t = max(0.0, min(1.0, t)) - 1; return 1 + 2.7 * t ** 3 + 1.7 * t ** 2

class Canvas:
    def __init__(self, spec):
        self.w, self.h = spec.get('size', [1280, 720])
        self.a, self.b, self.accent, self.ink = THEMES[spec.get('theme', 'midnight')]
        self.font_path = spec.get('font')
        ramp = Image.new('RGB', (1, 2)); ramp.putpixel((0, 0), self.a); ramp.putpixel((0, 1), self.b)
        self.base = ramp.resize((self.w, self.h), Image.BILINEAR).convert('RGBA')
        glow = Image.new('RGBA', (128, 128))
        ImageDraw.Draw(glow).ellipse([40, 40, 88, 88], fill=self.accent + (90,))
        side = int(max(self.w, self.h))
        self.glow = glow.filter(ImageFilter.GaussianBlur(14)).resize((side, side), Image.BILINEAR)
    def font(self, size):
        for f in (self.font_path, 'DejaVuSans-Bold.ttf', 'arialbd.ttf'):
            if f:
                try: return ImageFont.truetype(f, max(8, int(size)))
                except OSError:
                    if f == self.font_path: raise
        return ImageFont.load_default(size)
    def frame(self, t):
        img = self.base.copy()
        dx = int(self.w * .3 * math.sin(t * .7)); dy = int(self.h * .2 * math.cos(t * .5)) - self.h // 4
        img.paste(self.glow, (dx, dy), self.glow)
        return img
    def text(self, img, s, size, cx, cy, alpha=1.0, color=None, scale=1.0):
        if alpha <= 0: return
        font = self.font(size * scale); probe = ImageDraw.Draw(img)
        width = probe.textlength(s, font=font)
        if width > self.w * .88: font = self.font(size * scale * self.w * .88 / width)
        layer = Image.new('RGBA', img.size)
        ImageDraw.Draw(layer).text((cx, cy), s, font=font, anchor='mm', fill=(color or self.ink) + (int(255 * min(1, alpha)),))
        img.alpha_composite(layer)

def title(c, img, s, t, d):
    u = min(c.w, c.h); p = ease(t / .7)
    c.text(img, s['text'], u * .11, c.w / 2, c.h * .46 + (1 - p) * u * .12, p)
    half = c.w * .2 * ease((t - .35) / .6)
    if half > 1: ImageDraw.Draw(img).rounded_rectangle([c.w / 2 - half, c.h * .55, c.w / 2 + half, c.h * .55 + u * .012], u * .006, fill=c.accent)
    c.text(img, s.get('sub', ''), u * .045, c.w / 2, c.h * .62, ease((t - .6) / .6))

def lower_third(c, img, s, t, d):
    u = min(c.w, c.h); p = ease(t / .6) * (1 - ease((t - d + .5) / .5))
    x, y, bw = -c.w * .8 * (1 - p) + c.w * .06, c.h * .74, c.w * .7
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([x, y, x + bw, y + u * .17], u * .025, fill=c.a)
    draw.rectangle([x, y + u * .025, x + u * .015, y + u * .145], fill=c.accent)
    c.text(img, s['text'], u * .055, x + bw / 2, y + u * .062)
    c.text(img, s.get('sub', ''), u * .035, x + bw / 2, y + u * .125, color=c.accent)

def kinetic(c, img, s, t, d):
    words = s['text'].split(); step = d / len(words); i = min(len(words) - 1, int(t / step))
    local = t - i * step
    c.text(img, words[i], min(c.w, c.h) * .17, c.w / 2, c.h / 2, local / .08, c.accent if i % 2 else c.ink, .5 + .5 * back(local / .28))

def bars(c, img, s, t, d):
    u = min(c.w, c.h); data = s['data']; top = max(v for _, v in data) or 1
    c.text(img, s['text'], u * .06, c.w / 2, c.h * .14, ease(t / .5))
    slot = c.w * .84 / len(data); base = c.h * .78
    for i, (label, v) in enumerate(data):
        p = ease((t - .3 - i * .15) / .9); x = c.w * .08 + i * slot; h = c.h * .5 * v / top * p
        if h > 2: ImageDraw.Draw(img).rounded_rectangle([x + slot * .18, base - h, x + slot * .82, base], u * .012, fill=c.accent)
        c.text(img, f'{v * p:,.0f}', u * .032, x + slot / 2, base - h - u * .03, p)
        c.text(img, str(label), u * .03, x + slot / 2, base + u * .04, p)

def counter(c, img, s, t, d):
    u = min(c.w, c.h); p = ease(t / (d * .7))
    c.text(img, f"{s.get('prefix', '')}{s['value'] * p:,.0f}{s.get('suffix', '')}", u * .17, c.w / 2, c.h * .46, scale=.85 + .15 * back(t / .5))
    c.text(img, s.get('text', ''), u * .05, c.w / 2, c.h * .6, ease((t - .4) / .5), c.accent)

SCENES = {f.__name__: f for f in (title, lower_third, kinetic, bars, counter)}

def render(spec, out):
    c = Canvas(spec); fps = spec.get('fps', 30)
    if c.w % 2 or c.h % 2: sys.exit('Width and height must be even')
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{c.w}x{c.h}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE); clock = 0.0
    for s in spec['scenes']:
        d = float(s.get('seconds', 3))
        for n in range(int(d * fps)):
            t = n / fps; img = c.frame(clock + t); SCENES[s['type']](c, img, s, t, d)
            fade = min(1, t / .2, (d - t) / .2)
            if fade < 1: img = Image.blend(c.base, img, max(0, fade))
            proc.stdin.write(img.convert('RGB').tobytes())
        clock += d
    proc.stdin.close()
    if proc.wait(): sys.exit('FFmpeg failed')
    return clock

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    with open(sys.argv[1], encoding='utf-8') as f: print(render(json.load(f), sys.argv[2]), 'seconds rendered')
