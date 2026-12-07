# Labelled contact sheet from `hyperframes snapshot` frames. Edit time -> source time = edit + 0.50.
import subprocess, glob, re, sys
frames_dir, out = sys.argv[1], sys.argv[2]
notes = {0.6:"Pembuka", 6.0:"Sari kata", 9.0:"(b) Tag lokasi", 12.9:"(b) Anak panah Kaabah", 14.6:"(c) Punch-in 1.08x",
 17.7:"(d) SUSAH masuk", 18.75:"(d) Garis putus - BUKAN", 19.95:"(d) HINA terlepas", 21.6:"(d) SENANG - garis putus",
 22.6:"(d) Dua persamaan putus", 24.5:"Kembali ke wajah", 29.4:"(e) IMAN naik", 33.2:"(e) UJIAN tenggelam - teruk",
 34.9:"(e) UJIAN paling berat", 41.9:"(f) Senarai bertindan", 44.9:"(g) Label HINA tergantung", 47.8:"(g) Label terbalik - DIPILIH",
 50.1:"(g) Bakal kekasih Allah", 54.4:"Doa - tetamu Allah", 58.0:"Salam penutup"}
files = sorted(glob.glob(frames_dir + '/frame-*.png'))
F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
args = []; flt = []
for i, f in enumerate(files):
    t = float(re.search(r'at-([\d.]+)s', f).group(1))
    lab = f"#{i+1}   edit {t:.2f}s   asal {t+0.50:.2f}s"
    args += ['-i', f]
    flt.append(f"[{i}]scale=360:640,pad=360:716:0:76:color=0x111111,drawtext=text='{lab}':x=10:y=10:fontsize=19:fontcolor=white:fontfile={F},drawtext=text='{notes.get(t,'')}':x=10:y=42:fontsize=18:fontcolor=0xF2C14E:fontfile={F}[v{i}]")
n = len(files); layout = "|".join(f"{(i%5)*364}_{(i//5)*720}" for i in range(n))
fc = ";".join(flt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-frames:v', '1', '-q:v', '3', out], check=True)
