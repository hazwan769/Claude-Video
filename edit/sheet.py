import subprocess, glob, re, sys
frames_dir, out = sys.argv[1], sys.argv[2]
notes = {0.4:"Pembuka",1.3:"Punch-in 1.10x (tutup jump cut 1)",5.95:"Kata kunci kuning",6.7:"(a) besar-besar - mula",7.25:"(a) besar-besar - membesar",
 9.9:"Kembali 1.00x (tutup jump cut 2)",12.8:"Sebab 1",18.4:"Tak mustahil bagi Allah",25.9:"Peralihan ke sebab 2",29.9:"Mungkir janji",
 34.7:"Peralihan ke sebab 3",41.9:"Selamat berdoa",45.8:"Tag lokasi + Kaabah",50.5:"Doa untuk penonton",52.5:"Penutup"}
def src(t): return t+1.86 if t<0.94 else (t+2.66 if t<9.64 else t+3.22)
files=sorted(glob.glob(frames_dir+'/frame-*.png'))
F='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
args=[]; flt=[]
for i,f in enumerate(files):
    t=float(re.search(r'at-([\d.]+)s',f).group(1))
    lab=f"#{i+1}   edit {t:.2f}s   asal {src(t):.2f}s"
    args+=['-i',f]
    flt.append(f"[{i}]scale=360:640,pad=360:716:0:76:color=0x111111,drawtext=text='{lab}':x=10:y=10:fontsize=19:fontcolor=white:fontfile={F},drawtext=text='{notes.get(t,'')}':x=10:y=42:fontsize=18:fontcolor=0xFFD21F:fontfile={F}[v{i}]")
n=len(files); layout="|".join(f"{(i%5)*364}_{(i//5)*720}" for i in range(n))
fc=";".join(flt)+";"+"".join(f"[v{i}]" for i in range(n))+f"xstack=inputs={n}:layout={layout}:fill=0x000000"
subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',fc,'-frames:v','1','-q:v','3',out],check=True)
