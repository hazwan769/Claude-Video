"""Generate warm paper textures procedurally (seeded, deterministic).

Usage: python3 tools/gen_paper.py   (run from the project folder)
Writes assets/paper_bg.jpg (1080x1920) and assets/paper_note.jpg (900x1200).
"""
import numpy as np
from PIL import Image, ImageFilter


def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def blur(a, r):
    im = Image.fromarray(np.clip((a - a.min()) / (np.ptp(a) + 1e-6) * 255, 0, 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255.0 - 0.5


def paper(w, h, base_hex, seed, fiber_count=900, strength=1.0):
    rng = np.random.default_rng(seed)
    base = hex_rgb(base_hex)
    # Low-frequency mottling + fine grain
    mottle = blur(rng.random((h, w)), 60) * 0.9 + blur(rng.random((h, w)), 14) * 0.5
    grain = rng.normal(0, 1, (h, w)) * 0.018
    lum = 1.0 + (mottle * 0.07 + grain) * strength
    img = base[None, None, :] * lum[..., None]
    # Soft fibres: short faint strokes
    fib = Image.new("L", (w, h), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(fib)
    for _ in range(fiber_count):
        x, y = rng.random() * w, rng.random() * h
        ang = rng.random() * np.pi
        ln = 8 + rng.random() * 30
        d.line([(x, y), (x + np.cos(ang) * ln, y + np.sin(ang) * ln)], fill=int(40 + rng.random() * 60), width=1)
    fib = np.asarray(fib.filter(ImageFilter.GaussianBlur(0.6)), dtype=np.float32) / 255.0
    img = img * (1 - fib[..., None] * 0.10 * strength)
    # Gentle vignette (warm edges)
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    img = img * (1 - np.clip(r - 0.75, 0, 1)[..., None] * 0.10 * strength)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    paper(1080, 1920, "#e9dfc9", seed=7).save("assets/paper_bg.jpg", quality=92)
    paper(900, 1200, "#f5efe2", seed=11, fiber_count=500, strength=0.7).save("assets/paper_note.jpg", quality=92)
    print("ok")
