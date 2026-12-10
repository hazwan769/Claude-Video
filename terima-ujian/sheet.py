# Builds the frame-approval contact sheet from HyperFrames snapshot PNGs.
# Usage: python3 sheet.py SNAPSHOT_DIR OUT.jpg
import sys, glob, re
from PIL import Image, ImageDraw, ImageFont

KEEP = [(0.00, 22.60), (23.06, 33.36), (33.60, 74.40)]
def src(edit):
    acc = 0.0
    for a, b in KEEP:
        if edit <= acc + (b - a): return a + (edit - acc)
        acc += b - a
    return KEEP[-1][1]

NOTES = {
 0.6: "Pembuka, 1.00x", 2.6: "V1 Tag Masjid Quba'", 13.3: "Punch-in 1.12x + lencana 1",
 17.9: "V2 Skema di meja cikgu", 21.0: "V2 Sekolah > universiti", 22.9: "C1 dipotong, 1.00x",
 24.3: "V2 Skema dari cikgu", 29.2: "V2 'hint-hint' kekal (C2)",
 30.9: "V2 'dekat': skema dibuka", 33.2: "C3, 1.12x. V2b tiada anim.",
 41.0: "Lencana 2", 43.8: "V3 'Aku diuji...'", 47.9: "V3 Sebar ke ramai orang",
 50.6: "V4 Dua kemungkinan A/B", 52.9: "V4 A: sahabat sedih", 55.3: "V4 B: musuh gembira",
 56.6: "Lencana 3, 1.12x", 60.4: "V5 Cerita pada SATU orang", 62.3: "V5 Hati gelisah",
 64.8: "V5 Nasihat > hati tenang", 70.0: "V6 Ulang kaji 1-2-3", 73.4: "Penutup, 1.00x",
}
files = sorted(glob.glob(sys.argv[1] + "/frame-*.png"), key=lambda f: float(re.search(r"at-([\d.]+)s", f).group(1)))
B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
f1, f2 = ImageFont.truetype(B, 20), ImageFont.truetype(B, 18)
TW, TH, BAND, COLS, GAP = 300, 533, 72, 6, 6
rows = (len(files) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * (TW + GAP) + GAP, rows * (TH + BAND + GAP) + GAP + 60), (17, 17, 17))
d = ImageDraw.Draw(sheet)
d.text((GAP + 4, 16), "TERIMA UJIAN  -  frame approval v1  -  edit 73.70 s (asal 74.90 s)", font=ImageFont.truetype(B, 26), fill="white")
for i, f in enumerate(files):
    t = float(re.search(r"at-([\d.]+)s", f).group(1))
    x = GAP + (i % COLS) * (TW + GAP); y = 60 + GAP + (i // COLS) * (TH + BAND + GAP)
    d.text((x + 6, y + 6), f"#{i+1}  edit {t:.1f}s  asal {src(t):.1f}s", font=f1, fill="white")
    d.text((x + 6, y + 36), NOTES.get(t, ""), font=f2, fill=(255, 210, 31))
    sheet.paste(Image.open(f).convert("RGB").resize((TW, TH), Image.LANCZOS), (x, y + BAND))
sheet.save(sys.argv[2], quality=88)
print(len(files), "frames ->", sys.argv[2])
