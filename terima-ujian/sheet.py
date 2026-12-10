# Labelled contact sheet from `hyperframes snapshot` frames. usage: python3 sheet.py FRAMES_DIR OUT.jpg
import subprocess, glob, re, sys
frames_dir, out = sys.argv[1], sys.argv[2]
SEGS = [(0.00, 22.30), (22.76, 29.08), (29.72, 32.12), (33.52, 74.20)]
def src(t):
    acc = 0.0
    for a, b in SEGS:
        if t <= acc + (b - a): return a + t - acc
        acc += b - a
    return SEGS[-1][1]
NOTES = {0.6: "Tag lokasi Masjid Quba'", 2.9: "Anak panah ke masjid", 9.4: "Senarai semak 3 petak masuk",
 13.7: "Petak 1: Kembali pada Allah", 16.2: "Skema jawapan keluar dari kertas", 18.4: "Pembuat soalan + cop SEKOLAH",
 21.0: "Cop UNIVERSITI", 24.4: "Punch-in 1.08x (tutup C1)", 26.9: "'kita' jauh dari skema",
 30.1: "'dekat' - jarak memendek", 32.6: "EXAM dipangkah: ujian hidup", 38.2: "dekatlah dengan Allah",
 41.3: "Petak 2 + nota 'aku diuji'", 46.6: "Salinan nota tersebar", 48.6: "2 jari: garis bercabang dua",
 50.6: "Cabang 1: sahabat sedih", 53.5: "Cabang 2: musuh gembira", 57.2: "Petak 3 + orang dipercayai",
 59.4: "Nota dilipat ke SATU orang", 61.6: "Garis kusut jadi tenang", 66.4: "Rumusan: ingat tiga nasihat",
 68.6: "Rumusan (denyut setiap petak)", 70.9: "Salam penutup, grafik keluar"}
files = sorted(glob.glob(frames_dir + '/frame-*.png'))
F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
args, flt = [], []
for i, f in enumerate(files):
    t = float(re.search(r'at-([\d.]+)s', f).group(1))
    lab = f"#{i+1}   edit {t:.2f}s   asal {src(t):.2f}s"
    note = NOTES.get(t, '').replace("'", "’").replace(":", "\\:")
    args += ['-i', f]
    flt.append(f"[{i}]scale=360:640,pad=360:716:0:76:color=0x111111,drawtext=text='{lab}':x=10:y=10:fontsize=19:fontcolor=white:fontfile={F},"
               f"drawtext=text='{note}':x=10:y=42:fontsize=18:fontcolor=0xFFD21F:fontfile={F}[v{i}]")
n = len(files); cols = 6
layout = "|".join(f"{(i % cols) * 364}_{(i // cols) * 720}" for i in range(n))
fc = ";".join(flt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-frames:v', '1', '-q:v', '3', out], check=True)
