# Contact sheet from `hyperframes snapshot --keep` stills (at-<t>s.png), labelled with edit and source time.
import subprocess, glob, re, sys
from edl import SEGS
frames_dir, out = sys.argv[1], sys.argv[2]
NOTES = {0.6:"Pembuka", 2.8:"(B) Tag lokasi", 11.8:"(C) Musibah + 3 slot", 15.7:"(C) Cabang 1: Ujian", 22.4:"(C) Tiga cabang lengkap",
 30.8:"(D) Check diri: ? bergerak", 36.3:"(E) Ujian: naik tangga", 38.6:"(E) Naik darjat: puncak", 43.0:"(F) Teguran: atas jalan",
 45.9:"(F) Lupa: terpesong", 46.9:"(F) Allah tegur: isyarat", 49.4:"(F) Kembali ke jalan benar", 52.5:"(G) Balasan: tenang, gelap",
 56.0:"Tiada grafik", 60.5:"(H) Punch-in muhasabah", 64.9:"(I) Ulang: teguran", 68.5:"Selepas buang ayat Badar",
 74.0:"(K) 313 Tentera Badar", 76.5:"(K) Ujian: naik tangga", 79.8:"(K) Naik martabat", 84.0:"(L) Kita yang mana?", 88.2:"Penutup"}
def src(t):
    for es, ss, d in SEGS:
        if t <= es + d: return ss + t - es
    return SEGS[-1][1] + SEGS[-1][2]
files = sorted(glob.glob(frames_dir + '/at-*s.png'), key=lambda f: float(re.search(r'at-([\d.]+)s', f).group(1)))
F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
args, flt = [], []
for i, f in enumerate(files):
    t = float(re.search(r'at-([\d.]+)s', f).group(1))
    lab = f"#{i+1}   edit {t:.2f}s   asal {src(t):.2f}s"
    note = NOTES.get(t, '').replace(':', '\\:')
    args += ['-i', f]
    flt.append(f"[{i}]scale=360:640,pad=360:716:0:76:color=0x111111,drawtext=text='{lab}':x=10:y=10:fontsize=19:fontcolor=white:fontfile={F},drawtext=text='{note}':x=10:y=42:fontsize=18:fontcolor=0xFFD21F:fontfile={F}[v{i}]")
n = len(files); cols = 6
layout = "|".join(f"{(i%cols)*364}_{(i//cols)*720}" for i in range(n))
fc = ";".join(flt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-frames:v', '1', '-q:v', '3', out], check=True)
print(n, "frames ->", out)
