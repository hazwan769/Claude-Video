# Labelled contact sheet: edit time, source time, note. Usage: python3 sheet.py FRAMES_DIR OUT.jpg
import subprocess, glob, re, sys
frames_dir, out = sys.argv[1], sys.argv[2]
KEEP = [(0.00, 6.40), (6.78, 22.22), (22.80, 32.06), (33.56, 67.28), (67.92, 74.30)]
def src(t):
    acc = 0.0
    for a, b in KEEP:
        if t < acc + (b - a): return a + t - acc
        acc += b - a
    return KEEP[-1][1]
notes = {0.5:"Pembuka (footage asal)", 2.4:"Tag lokasi: Di Quba'", 6.6:"Punch-in 1.10x (tutup potongan 'ok,')",
 12.6:"Babak 1: kertas ujian + pembuat soalan", 15.5:"'skema jawapan' - skema muncul", 17.8:"Skema pergi ke pembuat soalan",
 21.95:"Potongan jeda + 'exam kita'", 24.5:"Anak panah: skema dari cikgu", 27.3:"Babak 2: skema kabur, jauh",
 30.0:"'mesti kena dekat' - dekat, jadi jelas", 31.6:"'dengan Allah' - gerbang bercahaya", 37.9:"'dekatlah dengan Allah' - jelas",
 42.2:"Babak 3: pembesar suara + belon", 43.5:"Riak ditarik balik, diredam", 48.3:"Babak 4: riak tersebar",
 51.6:"Sahabat sedih, tangan kosong", 53.6:"Musuh gembira", 58.7:"Babak 5: talian ke orang dipercayai",
 62.4:"Degup hati jadi tenang", 62.9:"Nasihat sampai, kita senyum", 66.6:"Babak 6: tiga nasihat", 70.6:"Salam penutup"}
files = sorted(glob.glob(frames_dir + '/frame-*.png'))
F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
args = []; flt = []
for i, f in enumerate(files):
    t = float(re.search(r'at-([\d.]+)s', f).group(1))
    lab = f"#{i+1}   edit {t:.2f}s   asal {src(t):.2f}s"
    args += ['-i', f]
    flt.append(f"[{i}]scale=360:640,pad=360:716:0:76:color=0x111111,drawtext=text='{lab}':x=10:y=10:fontsize=19:fontcolor=white:fontfile={F},"
               f"drawtext=text='{notes.get(t,'').replace(chr(39), chr(8217)).replace(':', ' ·')}':x=10:y=42:fontsize=17:fontcolor=0xFFD21F:fontfile={F}[v{i}]")
n = len(files); layout = "|".join(f"{(i%6)*364}_{(i//6)*720}" for i in range(n))
fc = ";".join(flt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-frames:v', '1', '-q:v', '3', out], check=True)
