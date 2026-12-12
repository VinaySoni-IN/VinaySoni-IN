#!/usr/bin/env python3
"""Generate the portfolio's image assets: a waving Android mascot GIF, PWA icons
and the social share card. Requires Pillow (`pip install pillow`).

    python3 tools/generate-assets.py

Everything is drawn from primitives so the art stays editable in code.
"""

import math
import os

from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
IMG = os.path.join(ASSETS, "img")

GREEN = (61, 220, 132, 255)
GREEN_DARK = (24, 150, 84, 255)
INK = (11, 17, 32, 255)
INK_SOFT = (17, 26, 45, 255)
CREAM = (247, 250, 248, 255)
WHITE = (255, 255, 255, 255)

SS = 4  # supersampling factor


def font(size, bold=True):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def draw_droid(height_px, arm_angle=0.0, color=GREEN, eye_color=WHITE, shadow=True):
    """Classic Android mascot: drawn large, cropped to its silhouette and scaled
    so its height equals `height_px`. Returns a transparent RGBA image.

    `arm_angle` (degrees) rotates the mascot's right arm around the shoulder;
    positive values lift it outward, the way the mascot waves hello.
    """
    S = 1400
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    cx = S / 2
    head_top = S * 0.20
    head_r = S * 0.24
    bw = head_r * 2                     # body width matches the head width
    head_base = head_top + head_r * 1.06
    body_top = head_base + S * 0.032
    body_h = bw * 0.58
    body_bottom = body_top + body_h
    arm_w = bw * 0.145
    arm_h = bw * 0.60
    leg_w = bw * 0.175
    leg_h = bw * 0.27
    gap = bw * 0.088
    r = arm_w / 2

    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)

    # Antennae, angled up and out behind the head.
    ax = head_r * 0.46
    for direction in (-1, 1):
        md.line([(cx + direction * ax, head_top + head_r * 0.34),
                 (cx + direction * ax * 1.78, head_top - S * 0.075)],
                fill=255, width=int(arm_w * 0.42), joint="curve")

    # Head: half-circle dome on a short straight base.
    md.pieslice([cx - head_r, head_top, cx + head_r, head_top + head_r * 2],
                start=180, end=360, fill=255)
    md.rectangle([cx - head_r, head_top + head_r * 0.5,
                  cx + head_r, head_base], fill=255)

    # Body
    md.rounded_rectangle([cx - bw / 2, body_top, cx + bw / 2, body_bottom],
                         radius=bw * 0.09, fill=255)

    # Legs
    for direction in (-1, 1):
        lx = cx + direction * bw * 0.235
        md.rounded_rectangle([lx - leg_w / 2, body_bottom + bw * 0.02,
                              lx + leg_w / 2, body_bottom + bw * 0.02 + leg_h],
                             radius=leg_w / 2, fill=255)

    # Arms, detached from the body by a thin gap.
    arms = Image.new("L", (S, S), 0)
    ad = ImageDraw.Draw(arms)
    for direction, angle in ((-1, 15), (1, arm_angle)):
        shoulder_x = cx + direction * (bw / 2 + gap + arm_w / 2)
        shoulder_y = body_top + arm_w * 0.6
        arm = Image.new("L", (S, S), 0)
        ImageDraw.Draw(arm).rounded_rectangle(
            [shoulder_x - arm_w / 2, shoulder_y - arm_w * 0.6,
             shoulder_x + arm_w / 2, shoulder_y - arm_w * 0.6 + arm_h],
            radius=r, fill=255)
        arms = ImageChops.lighter(arms, arm.rotate(
            -direction * angle, center=(shoulder_x, shoulder_y), resample=Image.BICUBIC))
    mask = ImageChops.lighter(mask, arms)

    img.paste(Image.new("RGBA", (S, S), color), (0, 0), mask)

    # Eyes
    d = ImageDraw.Draw(img)
    er = head_r * 0.185
    ey = head_top + head_r * 0.66
    for direction in (-1, 1):
        ex = cx + direction * head_r * 0.37
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=eye_color)

    bbox = img.getbbox()
    img = img.crop(bbox)
    w, h = img.size
    scale = height_px / h
    img = img.resize((max(1, int(w * scale)), height_px), Image.LANCZOS)

    if shadow:
        out = Image.new("RGBA", (img.width, img.height + int(height_px * 0.06)),
                        (0, 0, 0, 0))
        out.alpha_composite(img, (0, 0))
        ImageDraw.Draw(out).ellipse(
            [img.width * 0.06, img.height + height_px * 0.012,
             img.width * 0.94, img.height + height_px * 0.048], fill=(0, 0, 0, 55))
        img = out
    return img


def bubble(img, text, pop=1.0, anchor=(0.70, 0.17)):
    """Speech bubble with `text`, scaled by `pop` (0..1 for the pop-in)."""
    if pop <= 0.01:
        return img
    d = ImageDraw.Draw(img)
    w, h = img.size
    fs = int(h * 0.085 * pop)
    if fs < 4:
        return img
    f = font(fs)
    tw = d.textlength(text, font=f)
    pad_x, pad_y = h * 0.035 * pop, h * 0.025 * pop
    bw, bh = tw + pad_x * 2, fs + pad_y * 2
    x = w * anchor[0] - bw / 2
    y = h * anchor[1] - bh / 2
    radius = bh * 0.42
    d.rounded_rectangle([x, y, x + bw, y + bh], radius=radius, fill=CREAM,
                        outline=GREEN_DARK, width=max(2, int(h * 0.008 * pop)))
    # tail pointing down-left toward the mascot's head
    tail_x = x + bw * 0.30
    d.polygon([(tail_x, y + bh - 2), (tail_x - bh * 0.30, y + bh + bh * 0.42),
               (tail_x + bh * 0.34, y + bh - 2)], fill=CREAM)
    d.line([(tail_x, y + bh), (tail_x - bh * 0.30, y + bh + bh * 0.42),
            (tail_x + bh * 0.34, y + bh)], fill=CREAM, width=max(2, int(h * 0.008)))
    d.text((x + bw / 2, y + bh / 2 - fs * 0.08), text, font=f, fill=(16, 32, 26, 255),
           anchor="mm")
    return img


def sparkle(d, cx, cy, r, color, alpha=255):
    d.polygon([(cx, cy - r), (cx + r * 0.26, cy - r * 0.26), (cx + r, cy),
               (cx + r * 0.26, cy + r * 0.26), (cx, cy + r),
               (cx - r * 0.26, cy + r * 0.26), (cx - r, cy),
               (cx - r * 0.26, cy - r * 0.26)],
              fill=color + (alpha,) if len(color) == 3 else color)


def hero_frame(t, frames, size=340):
    """One frame of the waving hero animation."""
    s = size * SS
    canvas = Image.new("RGBA", (s, s), INK)

    # Soft radial glow, fading exactly to the background colour.
    glow = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    steps = 26
    for i in range(steps, 0, -1):
        f = i / steps
        rad = s * 0.62 * f
        a = int(26 * (1 - f) ** 1.4)
        gd.ellipse([s / 2 - rad, s * 0.52 - rad, s / 2 + rad, s * 0.52 + rad],
                   fill=(26, 120, 78, a))
    canvas.alpha_composite(glow)

    angle = 12 + 34 * math.sin(t * 2 * math.pi)  # wave
    bob = math.sin(t * 2 * math.pi) * s * 0.006

    droid = draw_droid(int(s * 0.62), arm_angle=angle)
    canvas.alpha_composite(droid, (int((s - droid.width) / 2),
                                  int(s * 0.915 - droid.height + bob)))

    d = ImageDraw.Draw(canvas)
    # Sparkles around the mascot
    ph = (t * 2 * math.pi)
    sparkle(d, s * 0.19, s * 0.34 + math.sin(ph) * s * 0.01, s * 0.020, GREEN,
            int(150 + 105 * math.sin(ph)))
    sparkle(d, s * 0.82, s * 0.56 + math.cos(ph) * s * 0.012, s * 0.014, (255, 238, 58),
            int(150 + 105 * math.cos(ph)))
    sparkle(d, s * 0.17, s * 0.70, s * 0.011, (255, 255, 255), 120)

    # Pop the "Hello!" bubble in during the first third of the loop.
    appear = min(1.0, max(0.0, (t - 0.04) / 0.22))
    ease = 1 - (1 - appear) ** 3
    bubble(canvas, "Hello!", pop=ease if ease > 0 else 0)

    return canvas.resize((size, size), Image.LANCZOS)


def build_hero_gif():
    size = 340
    frames_n = 24
    frames = []
    for i in range(frames_n):
        t = i / frames_n
        frames.append(hero_frame(t, frames_n, size=size))
    out = os.path.join(IMG, "android-hello.gif")
    pal = [f.convert("RGB").quantize(colors=150, method=Image.Quantize.MEDIANCUT,
                                     dither=Image.Dither.NONE) for f in frames]
    pal[0].save(out, save_all=True, append_images=pal[1:], duration=70, loop=0,
                optimize=True, disposal=2)
    frames[frames_n // 4].save(os.path.join(IMG, "android-hello.png"))
    print("wrote", out)


def rounded_mask(size, radius):
    m = Image.new("L", (size * SS, size * SS), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size * SS - 1, size * SS - 1],
                                        radius=radius * SS, fill=255)
    return m.resize((size, size), Image.LANCZOS)


def build_icon(size, maskable=False):
    s = size * SS
    bg = Image.new("RGBA", (s, s), INK)
    # subtle corner glow
    g = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.ellipse([-s * 0.2, -s * 0.2, s * 1.1, s * 1.1], fill=(20, 90, 60, 90))
    bg.alpha_composite(g)
    scale = 0.62 if maskable else 0.74
    droid = draw_droid(int(size * (0.56 if maskable else 0.64)), arm_angle=20,
                       shadow=False)
    bg.alpha_composite(droid, (int((size * SS - droid.width) / 2),
                               int((size * SS - droid.height) / 2)))
    img = bg.resize((size, size), Image.LANCZOS)
    if not maskable:
        rounded = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        rounded.paste(img, (0, 0), rounded_mask(size, size * 0.22))
        img = rounded
    return img


def build_og():
    W, H = 1200 * 2, 630 * 2
    canvas = Image.new("RGBA", (W, H), INK)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(30, 0, -1):
        f = i / 30
        rad = W * 0.26 * f
        gd.ellipse([W * 0.79 - rad, H * 0.56 - rad, W * 0.79 + rad, H * 0.56 + rad],
                   fill=(28, 130, 86, int(22 * (1 - f) ** 1.3)))
    canvas.alpha_composite(glow)
    d = ImageDraw.Draw(canvas)

    f_eyebrow = font(int(H * 0.035))
    f_name = font(int(H * 0.098))
    f_sub = font(int(H * 0.042))
    f_meta = font(int(H * 0.029))

    x = int(W * 0.07)
    d.text((x, int(H * 0.175)), "ANDROID APP DEVELOPER   ·   PWA DEVELOPER",
           font=f_eyebrow, fill=(61, 220, 132, 255))
    d.text((x, int(H * 0.245)), "Vinay Sanjay", font=f_name, fill=WHITE)
    d.text((x, int(H * 0.345)), "Soni", font=f_name, fill=WHITE)
    d.rounded_rectangle([x, int(H * 0.475), x + W * 0.030, int(H * 0.486)],
                        radius=H * 0.005, fill=(61, 220, 132, 255))
    d.text((x, int(H * 0.545)), "Offline-first Android & PWA apps built for",
           font=f_sub, fill=(206, 220, 214, 255))
    d.text((x, int(H * 0.615)), "one phone, one hand, a 3G connection.",
           font=f_sub, fill=(206, 220, 214, 255))
    d.text((x, int(H * 0.775)), "github.com/VinaySoni-IN", font=f_meta,
           fill=(140, 190, 164, 255))
    d.text((x, int(H * 0.83)), "vinaysoni-in.vercel.app", font=f_meta,
           fill=(140, 190, 164, 255))

    droid = draw_droid(int(H * 0.60), arm_angle=24)
    dx = int(W * 0.775 - droid.width / 2)
    dy = int(H * 0.88 - droid.height)
    canvas.alpha_composite(droid, (dx, dy))

    bubble(canvas, "Hello!", anchor=(0.775, 0.175))
    sparkle(d, W * 0.655, H * 0.30, H * 0.022, (255, 238, 58), 220)
    sparkle(d, W * 0.925, H * 0.45, H * 0.016, GREEN, 200)

    canvas = canvas.resize((1200, 630), Image.LANCZOS).convert("RGB")
    canvas.save(os.path.join(IMG, "og-cover.png"), optimize=True)
    print("wrote og-cover.png")


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    build_hero_gif()
    for size in (192, 512):
        build_icon(size).save(os.path.join(ASSETS, f"icon-{size}.png"), optimize=True)
    build_icon(512, maskable=True).save(os.path.join(ASSETS, "icon-maskable-512.png"),
                                        optimize=True)
    build_icon(180).save(os.path.join(ASSETS, "apple-touch-icon.png"), optimize=True)
    print("icons done")
    build_og()
