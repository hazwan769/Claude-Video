# Labeled contact sheet from `hyperframes snapshot` frames: edit time, source time, what to check.
# Usage: python3 sheet.py FRAMES_DIR OUT.jpg
import subprocess, glob, re, sys
frames_dir, out = sys.argv[1], sys.argv[2]
KEEP = [(0.55, 22.25), (23.30, 103.25), (103.70, 121.30)]
def src(t):
    for a, b in KEEP:
        if t <= b - a: return a + t
        t -= b - a
    return KEEP[-1][1]
notes = {0.5: "Pembuka (mula 0.55s)", 3.9: "B1 tag + anak panah ke bukit", 15.9: "B2 banyak dosa, anak panah ke bawah",
         16.85: "B2 anak panah naik, LAGI LAYAK", 21.6: "Sebelum potongan 1", 21.8: "Selepas potongan 1, punch-in 1.10x",
         26.0: "Kembali 1.00x (Jadi tuan-tuan)", 36.6: "B3 titik dosa, cincin membesar", 38.4: "B3 LEBIH LUAS",
         52.0: "B4 point 1", 53.2: "B4 point 2", 63.5: "B5 garis denyut", 64.4: "B5 MASIH ADA IMAN",
         77.2: "B6 riak bunyi (Labbaik)", 80.4: "B6 DIPANGGIL", 101.5: "Sebelum potongan 2",
         101.95: "Selepas potongan 2, punch-in 1.10x", 102.8: "B7 tali terurai, PUTUS HARAP", 112.8: "B8 tajuk",
         114.5: "B8 LEBIH NIKMAT", 118.6: "Penutup salam"}
files = sorted(glob.glob(frames_dir + '/frame-*.png'))
F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
COLS = 7; W, H, HDR = 300, 533, 70
args = []; flt = []
for i, f in enumerate(files):
    t = float(re.search(r'at-([\d.]+)s', f).group(1))
    lab = f"#{i+1}  edit {t:.2f}s  asal {src(t):.2f}s"
    args += ['-i', f]
    flt.append(f"[{i}]scale={W}:{H},pad={W}:{H+HDR}:0:{HDR}:color=0x111111,"
               f"drawtext=text='{lab}':x=8:y=10:fontsize=17:fontcolor=white:fontfile={F},"
               f"drawtext=text='{notes.get(t, '')}':x=8:y=38:fontsize=15:fontcolor=0xF2C14E:fontfile={F}[v{i}]")
n = len(files)
layout = "|".join(f"{(i % COLS) * (W + 4)}_{(i // COLS) * (H + HDR + 4)}" for i in range(n))
fc = ";".join(flt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-frames:v', '1', '-q:v', '3', out], check=True)
