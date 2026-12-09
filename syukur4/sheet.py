# Labelled contact sheet: edit time, source time, and what the frame shows.
import subprocess, glob, re, sys
sys.path.insert(0, ".")
frames_dir, out = sys.argv[1], sys.argv[2]
SEGS = [(0.00, 0.95, 52.50), (51.55, 52.95, 74.70), (73.30, 75.60, 89.90)]
def src(t):
    for es, a, b in SEGS:
        if es <= t < es + (b - a): return f"{a + t - es:.2f}s"
    return "beku 89.87s"
notes = {0.5:"Pembuka - sari kata sahaja",5.6:"Empat perkara - 4 slot kosong",10.3:"Yang pertama - slot 1 menyala",
 13.2:"Kad 1 + foto ditampal",15.6:"tak cipta kita - slot kosong",18.0:"Foto ditampal semula",19.0:"Foto ke penjuru",
 23.4:"Kad 2 - sebagai manusia",29.5:"Makhluk lain yang disebut",31.0:"Alhamdulillah - tag disapu keluar",
 38.8:"Kad 3 - beriman",40.2:"Anotasi sejak lahir",50.4:"Kad 4 - umat Nabi Muhammad",51.0:"Tindanan lengkap",
 52.3:"Ulang - footage sahaja",58.5:"Kiraan jari asal",69.0:"Label Masjid Nabawi + anak panah",71.5:"Kota Nabi Muhammad SAW",
 80.0:"Punch-in perlahan 1.00 ke 1.06",86.0:"Ayat terakhir",88.1:"Beku jadi polaroid",89.0:"Kad penutup"}
files = sorted(glob.glob(frames_dir + '/frame-*.png'))
F = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
args = []; flt = []
for i, f in enumerate(files):
    t = float(re.search(r'at-([\d.]+)s', f).group(1))
    lab = f"#{i+1}   edit {t:.2f}s   asal {src(t)}"
    args += ['-i', f]
    flt.append(f"[{i}]scale=360:640,pad=360:716:0:76:color=0x111111,drawtext=text='{lab}':x=10:y=10:fontsize=19:fontcolor=white:fontfile={F},drawtext=text='{notes.get(t,'')}':x=10:y=42:fontsize=18:fontcolor=0xFFD21F:fontfile={F}[v{i}]")
n = len(files); layout = "|".join(f"{(i%6)*364}_{(i//6)*720}" for i in range(n))
fc = ";".join(flt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',fc,'-frames:v','1','-q:v','3',out], check=True)
