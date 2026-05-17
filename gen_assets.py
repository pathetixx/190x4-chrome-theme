#!/usr/bin/env python3
# 190x4 Chrome theme — asset generator. Palette = canonical --x4- tokens.
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance

OUT = os.path.join(os.path.dirname(__file__), "images")
os.makedirs(OUT, exist_ok=True)

DEEP   = (6, 6, 10)
BASE   = (10, 10, 15)
PANEL  = (17, 17, 26)
ELEV   = (24, 24, 34)
RED    = (255, 26, 58)
REDBR  = (255, 45, 77)
ORANGE = (255, 107, 26)
TEXT   = (232, 232, 236)
MUTED  = (122, 122, 136)
CYAN   = (26, 220, 255)

FONT = "/tmp/Orbitron.ttf"
def orbi(size, wght=900):
    f = ImageFont.truetype(FONT, size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f

def vgrad(w, h, top, bot):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(round(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        for x in range(w): px[x, y] = c
    return img

def hexgrid(img, color, alpha, s=34):
    w, h = img.size
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    dx = s * 1.5
    dy = s * math.sqrt(3)
    col = 0
    x = -s
    while x < w + s:
        off = 0 if col % 2 == 0 else dy / 2
        y = -s
        while y < h + s:
            cy = y + off
            pts = [(x + s * math.cos(math.radians(a)),
                    cy + s * math.sin(math.radians(a))) for a in range(0, 360, 60)]
            d.line(pts + [pts[0]], fill=color + (alpha,), width=1)
            y += dy
        x += dx
        col += 1
    img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"))

def scanlines(img, alpha=14, period=3):
    w, h = img.size
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(0, h, period):
        d.line([(0, y), (w, y)], fill=(0, 0, 0, alpha))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def glow_line(img, y, color, core=2, spread=26, peak=150):
    """Neon edge: solid core + gaussian-ish falloff downward."""
    w, h = img.size
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for i in range(spread):
        a = int(peak * (1 - i / spread) ** 2.2)
        d.line([(0, y + i), (w, y + i)], fill=color + (a,))
        d.line([(0, y - i), (w, y - i)], fill=color + (a // 3,))
    d.rectangle([0, y - core // 2, w, y + core // 2], fill=color + (255,))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

W = 1920  # x-tiled strips

def frame(name, top, bot, line, line_on=True, hexa=RED, hxA=10, sl=12):
    img = vgrad(W, 128, top, bot)
    hexgrid(img, hexa, hxA)
    img = scanlines(img, sl, 3)
    if line_on:
        img = glow_line(img, 4, line, core=3, spread=30, peak=170)
    else:
        ImageDraw.Draw(img).rectangle([0, 0, W, 2], fill=line)
    img.save(f"{OUT}/{name}.png")

# --- frames -----------------------------------------------------------------
frame("frame", DEEP, BASE, RED)
frame("frame_inactive", DEEP, BASE, MUTED, line_on=False, hxA=7, sl=9)
frame("frame_incognito", (3, 2, 5), (8, 5, 4), ORANGE, hexa=ORANGE, hxA=11)
frame("frame_incognito_inactive", (3, 2, 5), (8, 5, 4), (110, 70, 40),
      line_on=False, hexa=ORANGE, hxA=7, sl=9)

# --- toolbar (also the active tab) — dark panel, restrained red underline ----
tb = vgrad(W, 128, PANEL, (15, 15, 23))
tb = scanlines(tb, 7, 4)
ov = Image.new("RGBA", (W, 128), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
for i in range(6):                       # tight 6px glow, no full-strip bloom
    d.line([(0, 124 - i), (W, 124 - i)],
           fill=RED + (int(70 * (1 - i / 6) ** 2),))
d.rectangle([0, 125, W, 127], fill=RED + (230,))   # 2px hairline only
tb = Image.alpha_composite(tb.convert("RGBA"), ov).convert("RGB")
tb.save(f"{OUT}/toolbar.png")

# --- inactive tab background (darker so active tab pops) ---------------------
tabbg = vgrad(W, 128, BASE, DEEP)
tabbg = scanlines(tabbg, 11, 4)
ImageDraw.Draw(tabbg).rectangle([0, 126, W, 128], fill=(40, 14, 22))
tabbg.save(f"{OUT}/tab_bg.png")

# --- window control bay: darker than frame + red top accent (HUD module) ----
wc = vgrad(600, 128, (8, 8, 12), DEEP)
wc = scanlines(wc, 9, 3)
ImageDraw.Draw(wc).rectangle([0, 0, 600, 2], fill=RED)
wc.save(f"{OUT}/window_control_bg.png")

# --- frame overlay: glitch "190x4" wordmark, centered in the tab strip ------
# Left-anchored fixed-offset: canvas spans the maximised window so the mark
# lands at window-center. Tuned for 2560-wide (2K) maximised @100% scaling.
WIN_W = 2560
ov = Image.new("RGBA", (WIN_W, 56), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
f = orbi(26, 900)
txt = "190x4"
tb = d.textbbox((0, 0), txt, font=f)
tw = tb[2] - tb[0]
x0 = (WIN_W - tw) // 2 - tb[0]            # horizontal center of the window
y0 = 7 - tb[1]                            # raised: high in the tab-strip band
def stamp(dx, dy, col, a):
    d.text((x0 + dx, y0 + dy), txt, font=f, fill=col + (a,))
stamp(2, 1, RED, 150)         # chromatic split R
stamp(-2, -1, CYAN, 130)      # chromatic split C
stamp(0, 0, TEXT, 245)        # core
cx = x0 + tw // 2
d.rectangle([x0, y0 + tb[3] + 3, x0 + tw, y0 + tb[3] + 5],
            fill=RED + (220,))                                   # underline
for s in (1, -1):                                                # data ticks
    for i in range(3):
        gx = cx + s * (tw // 2 + 12 + i * 8)
        d.rectangle([gx, y0 + 4, gx + 3, y0 + 20], fill=RED + (200 - i * 60,))
ov.filter(ImageFilter.GaussianBlur(0.4)).save(f"{OUT}/frame_overlay.png")

# inactive overlay = dim mono variant, same center
ov2 = Image.new("RGBA", (WIN_W, 56), (0, 0, 0, 0))
ImageDraw.Draw(ov2).text((x0, y0), txt, font=f, fill=MUTED + (140,))
ov2.save(f"{OUT}/frame_overlay_inactive.png")

# --- NTP wallpaper: widescreen / ultrawide-safe command-center scene --------
# Chrome centers theme_ntp_background at native size (no scaling). Big canvas +
# edges driven to exactly NTP_BG => image melts into the infinite background
# fill, so it stays seamless on 1080p, 1440p, 4K and 21:9 / 32:9 ultrawide.
NTP_BG = (6, 6, 10)                       # MUST equal manifest colors.ntp_background
NW, NH = 3840, 1620
bg = Image.new("RGB", (NW, NH), NTP_BG)

# soft central lift toward BASE — built small then upscaled (C-level, fast)
sm = (NW // 8, NH // 8)
rad = Image.new("L", sm, 0)
rd = ImageDraw.Draw(rad)
for i in range(60):
    t = i / 60
    rx, ry = sm[0] * 0.62 * (1 - t), sm[1] * 0.70 * (1 - t)
    rd.ellipse([sm[0] / 2 - rx, sm[1] / 2 - ry,
                sm[0] / 2 + rx, sm[1] / 2 + ry], fill=int(255 * (1 - t) ** 1.8))
rad = rad.resize((NW, NH), Image.BILINEAR).filter(ImageFilter.GaussianBlur(120))
bg = Image.composite(Image.new("RGB", (NW, NH), (22, 20, 30)), bg, rad)

hexgrid(bg, RED, 9, 54)

# damped red glow (~/2.5 vs v1), kept off the edges so the border stays NTP_BG
glow = Image.new("RGBA", (NW, NH), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for (gx, gy, r, a) in [(NW * 0.20, NH * 1.00, 1100, 46),
                       (NW * 0.84, NH * 0.02, 950, 38),
                       (NW * 1.00, NH * 0.94, 880, 30)]:
    gd.ellipse([gx - r, gy - r, gx + r, gy + r], fill=RED + (a,))
glow = glow.filter(ImageFilter.GaussianBlur(320))
bg = Image.alpha_composite(bg.convert("RGBA"), glow).convert("RGB")

# centered logo — single clean alpha paste (no screen-blend => no doubling)
logo = Image.open("/tmp/x4logo.png").convert("RGB")
lw = 1820
logo = logo.resize((lw, round(lw * logo.size[1] / logo.size[0])),
                    Image.LANCZOS)
L = logo.convert("L")
mask = L.point(lambda v: int(min(255, (v / 255) ** 1.04 * 255)))
tint = Image.merge("RGB", (L,
                           L.point(lambda v: int(v * 0.22)),
                           L.point(lambda v: int(v * 0.28))))
bg.paste(tint, ((NW - lw) // 2, (NH - logo.size[1]) // 2), mask)

bg = scanlines(bg, 14, 4)

# hard guarantee: every edge fades to exactly NTP_BG -> seamless at any aspect
edge = Image.new("L", (NW, NH), 0)
m = int(min(NW, NH) * 0.10)
ImageDraw.Draw(edge).rectangle([m, m, NW - m, NH - m], fill=255)
edge = edge.filter(ImageFilter.GaussianBlur(int(m * 0.7)))
bg = Image.composite(bg, Image.new("RGB", (NW, NH), NTP_BG), edge)

bg.save(f"{OUT}/ntp.png", optimize=True)

# --- NTP attribution badge (bottom-right credit) ----------------------------
at = Image.new("RGBA", (460, 60), (0, 0, 0, 0))
d = ImageDraw.Draw(at)
fa = orbi(20, 800)
d.rectangle([0, 18, 10, 42], fill=RED + (230,))
d.text((22, 16), "190x4 // COMMAND CENTER", font=fa, fill=RED + (235,))
at = at.filter(ImageFilter.GaussianBlur(0.3))
at.save(f"{OUT}/ntp_attribution.png")

print("assets:", sorted(os.listdir(OUT)))
