# Contact sheet from HyperFrames snapshot frames: edit time, source file + source time, note.
import subprocess, glob, re, sys
frames_dir, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, '.')
CLIPS = [("Sabeel", 0.000, 0.000, 20.667), ("WA0070", 20.667, 76.0, 5.0), ("WA0070", 25.667, 57.0, 8.0), ("WA0070", 33.667, 87.5, 4.0),
         ("164123", 37.667, 0.0, 34.3), ("WA0085", 71.967, 0.0, 11.87), ("WA0081", 83.837, 0.0, 10.5), ("Sabeel", 94.337, 20.667, 1.466)]
NOTES = {0.8: "Sabeel asal (lagu dibuang)", 10.0: "Sabeel asal", 18.0: "Sabeel asal", 21.6: "Agihan: label", 29.0: "Agihan: buka kotak",
         35.0: "Agihan: serah pek", 38.6: "Ucapan: sari kata", 48.6: "Wakaf -> Masjidil Haram", 54.4: "Kolaj: 16 naskhah",
         58.3: "Kolaj: 10 kursi", 63.6: "Analogi: guna/baca", 67.5: "Analogi: pahala berpanjangan", 68.9: "Analogi: hingga akhirat",
         73.6: "Kursi: label", 80.0: "Pintu 84", 86.0: "Al-Quran: label", 93.0: "Al-Quran di rak", 95.2: "Kad Terima Kasih"}
def src(t):
    for f, es, ss, d in CLIPS:
        if es <= t < es + d: return f, ss + t - es
    return "-", 0
files = sorted(glob.glob(frames_dir + '/frame-*.png'))
F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
args = []; flt = []
for i, f in enumerate(files):
    t = float(re.search(r'at-([\d.]+)s', f).group(1)); sf, st = src(t)
    lab = f"#{i+1}  edit {t:.1f}s  |  {sf} {st:.1f}s"
    args += ['-i', f]
    flt.append(f"[{i}]scale=330:587,pad=330:660:0:73:color=0x111111,drawtext=text='{lab}':x=8:y=8:fontsize=17:fontcolor=white:fontfile={F},"
               f"drawtext=text='{NOTES.get(t, '')}':x=8:y=38:fontsize=17:fontcolor=0xFFD21F:fontfile={F}[v{i}]")
n = len(files); cols = 6
layout = "|".join(f"{(i % cols) * 334}_{(i // cols) * 664}" for i in range(n))
fc = ";".join(flt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-frames:v', '1', '-q:v', '3', out], check=True)
