"""Generate the social-preview image (docs/og-image.png) and favicon (docs/favicon.svg).

Run: python scripts/build_og_image.py
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SAMPLES = DOCS / "samples"
W, H = 1200, 630

BG = (7, 10, 15)
TEXT = (230, 237, 247)
MUTED = (147, 161, 181)
GREEN = (125, 211, 167)
BLUE = (138, 180, 255)
PURPLE = (201, 139, 255)
LINE = (31, 43, 60)

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
FONT_MONO = r"C:\Windows\Fonts\consola.ttf"


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def gradient_color(t):
    # green -> blue -> purple
    if t < 0.5:
        return lerp(GREEN, BLUE, t / 0.5)
    return lerp(BLUE, PURPLE, (t - 0.5) / 0.5)


def rounded_rect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")

    # soft glows
    for cx, cy, r, color, a in [
        (1000, -80, 520, BLUE, 26),
        (-60, 200, 420, GREEN, 22),
        (700, 700, 480, PURPLE, 14),
    ]:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color + (a,))

    # subtle grid dots
    for x in range(40, W, 48):
        for y in range(40, H, 48):
            d.point((x, y), fill=(255, 255, 255, 10))

    f_title = ImageFont.truetype(FONT_BOLD, 78)
    f_sub = ImageFont.truetype(FONT_REG, 30)
    f_pill = ImageFont.truetype(FONT_MONO, 22)
    f_url = ImageFont.truetype(FONT_MONO, 22)

    x0 = 64
    # logo mark
    rounded_rect(d, (x0, 56, x0 + 52, 108), 13, fill=None)
    for i in range(52):
        d.line((x0 + i, 56, x0 + i, 108), fill=gradient_color(i / 51))
    rounded_rect(d, (x0, 56, x0 + 52, 108), 13, outline=None)
    d.text((x0 + 14, 66), "AI", font=ImageFont.truetype(FONT_BOLD, 26), fill=(6, 18, 26))

    # title
    d.text((x0, 140), "AI Model Tests", font=f_title, fill=TEXT)

    # gradient underline
    bar_y = 238
    for i in range(340):
        d.line((x0 + i, bar_y, x0 + i, bar_y + 5), fill=gradient_color(i / 339) + (255,))

    d.text((x0, 262), "Reproducible smoke tests for", font=f_sub, fill=MUTED)
    d.text((x0, 300), "LLM & agentic models", font=f_sub, fill=MUTED)

    # pills
    pills = ["47 tests", "12 categories", "PASS / PARTIAL / FAIL"]
    px, py = x0, 370
    for label in pills:
        tw = d.textlength(label, font=f_pill)
        bw = tw + 36
        rounded_rect(d, (px, py, px + bw, py + 44), 10, fill=(17, 24, 38), outline=LINE)
        d.text((px + 18, py + 10), label, font=f_pill, fill=(201, 215, 230))
        px += bw + 12

    # sample thumbnails 2x2 on the right
    thumbs = ["svg-lobster.jpg", "game-mario.jpg", "blender-clock.jpg", "city3d.jpg"]
    tw_, th_ = 236, 148
    ox, oy, gap = 764, 150, 14
    for i, name in enumerate(thumbs):
        p = SAMPLES / name
        if not p.exists():
            continue
        im = Image.open(p).convert("RGB")
        im.thumbnail((tw_, th_), Image.LANCZOS)
        tile = Image.new("RGB", (tw_, th_), (14, 21, 32))
        tile.paste(im, ((tw_ - im.width) // 2, (th_ - im.height) // 2))
        mask = Image.new("L", (tw_, th_), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw_, th_), radius=12, fill=255)
        cx = ox + (i % 2) * (tw_ + gap)
        cy = oy + (i // 2) * (th_ + gap)
        img.paste(tile, (cx, cy), mask)
        d.rounded_rectangle((cx, cy, cx + tw_, cy + th_), radius=12, outline=LINE, width=1)

    # footer url
    d.text((x0, H - 64), "ildargiv.github.io/ai-model-tests", font=f_url, fill=MUTED)
    d.text((W - 64 - 170, H - 64), "github.com/ildargiv", font=f_url, fill=MUTED)

    out = DOCS / "og-image.png"
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, round(out.stat().st_size / 1024), "KB")

    # favicon
    (DOCS / "favicon.svg").write_text(
        """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7dd3a7"/>
      <stop offset="0.55" stop-color="#8ab4ff"/>
      <stop offset="1" stop-color="#c98bff"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="14" fill="url(#g)"/>
  <text x="32" y="41" font-family="Segoe UI, Arial, sans-serif" font-size="24" font-weight="700"
        text-anchor="middle" fill="#06121a">AI</text>
</svg>
""",
        encoding="utf-8",
    )
    print("wrote", DOCS / "favicon.svg")


if __name__ == "__main__":
    main()
