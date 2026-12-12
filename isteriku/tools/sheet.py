"""Label HyperFrames snapshots and build a phone-readable, paginated contact sheet.

Usage: python3 tools/sheet.py preview/v1   (expects preview/v1/raw/frame-NN-at-Ts.png)
Writes preview/v1/frames/NN_scene_T.jpg and preview/v1/contact_sheet_v1_pN.jpg
"""
import glob
import json
import os
import re
import sys
from PIL import Image, ImageDraw, ImageFont

FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"

base = sys.argv[1]
ver = os.path.basename(base.rstrip("/"))
cues = json.load(open("cues.json"))
scenes = cues["scenes"]


def scene_for(t):
    for s in scenes:
        if s["start"] <= t < s["start"] + s["dur"] + 1e-6:
            return s
    return scenes[-1]


def ts(t):
    return f"{int(t // 60):02d}:{t % 60:04.1f}"


frames = sorted(glob.glob(f"{base}/raw/frame-*-at-*s.png"), key=lambda p: int(re.search(r"frame-(\d+)", p).group(1)))
os.makedirs(f"{base}/frames", exist_ok=True)
labelled = []
for n, p in enumerate(frames, 1):
    t = float(re.search(r"-at-([\d.]+)s", p).group(1))
    sc = scene_for(t)
    im = Image.open(p).convert("RGB")
    W, H = im.size
    bar = 120
    out = Image.new("RGB", (W, H + bar), (34, 33, 31))
    out.paste(im, (0, bar))
    d = ImageDraw.Draw(out)
    d.text((36, 22), f"#{n:02d}  {sc['label']}", font=ImageFont.truetype(FONT_B, 44), fill=(245, 239, 226))
    d.text((36, 74), f"{ver}  ·  output {ts(t)}  ·  1080x1920", font=ImageFont.truetype(FONT_R, 30), fill=(233, 86, 50))
    name = f"{base}/frames/{n:02d}_{sc['id']}_{t:05.2f}s.jpg"
    out.save(name, quality=90)
    labelled.append((name, n, sc, t))

# Paginated sheet: 2 x 2 per page, each tile 520 px wide (readable on a phone)
TW = 520
TH = int(TW * (1920 + 120) / 1080)
G = 16
cols, rows = 2, 2
per = cols * rows
pages = [labelled[i:i + per] for i in range(0, len(labelled), per)]
for pi, page in enumerate(pages, 1):
    head = 110
    sheet = Image.new("RGB", (cols * TW + (cols + 1) * G, head + rows * TH + (rows + 1) * G), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    d.text((G + 4, 18), f"Isteriku — contact sheet {ver}", font=ImageFont.truetype(FONT_B, 36), fill=(245, 239, 226))
    d.text((G + 4, 64), f"halaman {pi}/{len(pages)}  ·  frame #{page[0][1]:02d}–#{page[-1][1]:02d}  ·  9:16, 40 s", font=ImageFont.truetype(FONT_R, 24), fill=(200, 196, 188))
    for k, (name, n, sc, t) in enumerate(page):
        tile = Image.open(name).resize((TW, TH), Image.LANCZOS)
        x = G + (k % cols) * (TW + G)
        y = head + G + (k // cols) * (TH + G)
        sheet.paste(tile, (x, y))
    sheet.save(f"{base}/contact_sheet_{ver}_p{pi}.jpg", quality=88)
print(f"{len(labelled)} frames, {len(pages)} pages")
