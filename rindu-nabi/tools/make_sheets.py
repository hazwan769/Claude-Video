"""Numbered, labelled contact sheets (2 x 3 per page, phone-readable) + full-size JPGs.
Usage: python3 tools/make_sheets.py <snapshot_dir> <out_dir> <version>"""
import sys, glob, os, re
from PIL import Image, ImageDraw, ImageFont
src, out, ver = sys.argv[1], sys.argv[2], sys.argv[3]
LABELS_V1 = [
 ("S1 Hook", "thumbnail: 'Mana mungkin'"), ("S1 Hook", "'orang' grey to ink"), ("S1 Hook", "'rindu' lands + underline"), ("S1 Hook", "full line hold"),
 ("S2 Persoalan", "card rises, 'Dijemput'"), ("S2 Persoalan", "line complete, pan in card"), ("S2 Persoalan", "pan ends on calligraphy"),
 ("S3 Penerangan", "two lights travel"), ("S3 Penerangan", "punch-in on 'jumpa'"), ("S3 Penerangan", "hold"),
 ("S4 Rindu", "calligraphy, 'Maka wujudkanlah'"), ("S4 Rindu", "'tidak bertepi' rings"), ("S4 Rindu", "'paling dalam' push-in"),
 ("S5 Kelak", "'Kelak' letter by letter"), ("S5 Kelak", "pause: dawn rises"), ("S5 Kelak", "image rises, 'kau akan dijemput'"),
 ("S5 Kelak", "'untuk bertemu...' + label"), ("S5 Kelak", "zoom-out complete"),
 ("S6 Takeaway", "on the dunes: 'Di dunia'"), ("S6 Takeaway", "tilt up: 'dan'"), ("S6 Takeaway", "'di akhirat' hold"), ("S6 End card", "calligraphy + title"),
]
LABELS_V2 = [  # third field: what changed since v1 ("" = unchanged)
 ("S1 Hook", "thumbnail: 'Mana mungkin'", ""), ("S1 Hook", "'orang' grey to ink", ""), ("S1 Hook", "'rindu' lands + underline", ""), ("S1 Hook", "full line hold", ""),
 ("S2 Persoalan", "card rises, 'Dijemput'", ""), ("S2 Persoalan", "line complete, pan in card", ""), ("S2 Persoalan", "pan ends on calligraphy", ""),
 ("S3 Penerangan", "two lights travel", ""), ("S3 Penerangan", "punch-in on 'jumpa'", ""), ("S3 Penerangan", "hold", ""),
 ("S4 Rindu", "calligraphy, 'Maka wujudkanlah'", "CHANGED: no Maulid text"), ("S4 Rindu", "'tidak bertepi' rings", "CHANGED: no Maulid text"), ("S4 Rindu", "'paling dalam' push-in", "CHANGED: no Maulid text"),
 ("S5 Kelak", "'Kelak' letter by letter", ""), ("S5 Kelak", "pause: dawn rises", ""), ("S5 Kelak", "image rises, 'kau akan dijemput'", ""),
 ("S5 Kelak", "'untuk bertemu...' + label", ""), ("S5 Kelak", "zoom-out complete", ""),
 ("S6 Takeaway", "dunes: 'Di dunia' (take 2)", "CHANGED: take 2 timing"), ("S6 Takeaway", "'dan', camera about to tilt", "CHANGED: take 2 timing"),
 ("S6 Takeaway", "'di akhirat' lands", "CHANGED: take 2 timing"), ("S6 Takeaway", "'di akhirat' hold", "CHANGED"),
 ("S6 End card", "calligraphy + title + CTA in", "NEW: CTA proposal"), ("S6 End card", "final frame, CTA hold", "NEW: CTA proposal"),
]
# v3: only the end card changes visually (name line added; CTA cues 0.05-0.1 s earlier). Music changed (audio only).
LABELS_V3 = [(sc, note, "") for sc, note, _ in LABELS_V2[:22]] + [
    ("S6 End card", "calligraphy + title + CTA + name", "NEW: Hazwan Padzil"), ("S6 End card", "final frame, CTA + name hold", "NEW: Hazwan Padzil"),
]
LABELS = {"v1": [l + ("",) for l in LABELS_V1], "v2": LABELS_V2, "v3": LABELS_V3}[ver]
def f(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
frames = sorted(glob.glob(os.path.join(src, "frame-*.png")))
items = []
for i, p in enumerate(frames):
    t = float(re.search(r"at-([\d.]+)s", p).group(1))
    ts = f"0:{t:04.1f}"
    scene, note, chg = LABELS[i]
    im = Image.open(p).convert("RGB")
    name = f"{ver}_{i+1:02d}_{scene.split()[0]}_t{t:05.2f}s.jpg"
    im.save(os.path.join(out, "frames", name), quality=88)
    items.append((i + 1, scene, note, ts, im, chg))
FW, FH, LH, G, HH = 480, 853, 124, 20, 110
per = 6
pages = [items[k:k + per] for k in range(0, len(items), per)]
for pi, page in enumerate(pages):
    rows = (len(page) + 1) // 2
    W = 2 * FW + 3 * G; H = HH + rows * (LH + FH + G) + G
    sheet = Image.new("RGB", (W, H), (18, 18, 22)); d = ImageDraw.Draw(sheet)
    d.text((G, 24), f"Rindu Nabi · 9:16 · {ver} · frame review", font=f(34, True), fill=(240, 230, 205))
    d.text((G, 68), f"page {pi+1}/{len(pages)} · actual HyperFrames snapshots · not a video", font=f(24), fill=(170, 170, 185))
    for k, (n, scene, note, ts, im, chg) in enumerate(page):
        x = G + (k % 2) * (FW + G); y = HH + (k // 2) * (LH + FH + G)
        d.text((x, y + 6), f"#{n:02d}  {ts}  {scene}", font=f(28, True), fill=(226, 191, 116))
        d.text((x, y + 46), note, font=f(24), fill=(220, 220, 230))
        if chg:
            tw = d.textlength(chg, font=f(20, True))
            d.rounded_rectangle((x, y + 82, x + tw + 20, y + 114), 8, fill=(170, 60, 60))
            d.text((x + 10, y + 87), chg, font=f(20, True), fill=(255, 255, 255))
        sheet.paste(im.resize((FW, FH), Image.LANCZOS), (x, y + LH))
    sheet.save(os.path.join(out, f"contact_sheet_{ver}_p{pi+1}.jpg"), quality=88)
print(len(items), "frames,", len(pages), "pages")
