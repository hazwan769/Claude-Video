# REVIEW — v8 (visual v5 diluluskan; preview MP4 v8 dirender, menunggu kelulusan MP4)

## v8 (permintaan pengguna: "masukkan muzik forever love pada video")
- Visual tidak berubah (v5). Muzik: "Forever Love" — Ahjay Stelino, Mixkit (Mixkit Stock Music Free License; tiada kredit diwajibkan menurut Mixkit).
- Suntingan (`tools/music_stock.py`): 75 BPM, bar 3.2 s, downbeat diukur dari onset. Asal 0:00.10–0:27.36 (diregang +1.3% tanpa ubah pic) → 0–26.9 s; asal 1:15.35–1:21.77 (bar pengantar + bar paling kuat) → 26.9–33.3 s, kemuncak tepat 30.10 s; asal 1:40.96–tamat (penamat asal + gema) → 33.3–40 s. Crossfade equal-power 0.25 s pada setiap sambungan. Limiter lembut -1 dBFS.
- Disimpan: v7 seruling `assets/audio/soundtrack_v7_seruling.wav`, v6 piano, v5 ambient.
- check: 0 error, 0 warning, 1 info.
- render -o renders/isteriku_preview_v8.mp4, 2 min 20 s. H.264 1080x1920 yuv420p, 30 fps, 1200 frame, 40.000 s; AAC 48 kHz stereo; decode penuh tanpa ralat.
- Frame v8 vs MP4 v5 (0, 5, 15, 26, 30.5, 35, 39.5 s): beza 0.00/255 (visual identik).
- Audio dalam MP4: -16.0 LUFS, true peak -1.0 dBFS, 0 sampel clipping; selari dengan soundtrack.wav (offset 0 ms). Onset terkuat pada sambungan: 26.90 s, 30.10 s, 33.34 s.
- Belum: audio/sambungan didengar oleh manusia (Claude hanya mengukur); final export (menunggu kelulusan berasingan).

## Calon trek bebas royalti (permintaan pengguna: "cari trek bebas royalti")
- Pixabay Music: disekat (HTTP 403) dari persekitaran ini; tidak disemak.
- Mixkit, kategori Flute, lesen "Mixkit Stock Music Free License" (https://mixkit.co/license/#musicFree, dinyatakan dalam metadata setiap trek). Salinan asal disimpan dalam `assets/audio/stock/` (git-ignored):
  - 38 Forever Love — Ahjay Stelino; 37 Love is Eternal — Ahjay Stelino; 43 True Love — Ahjay Stelino; 660 Wedding 02 — Francisco Alvear; 1106 Love Will Find A Way — Michael Ramir C.; 21 Indian Meditations — Ahjay Stelino; 19 Special Days — Ahjay Stelino.
- Preview disamakan ke -16 LUFS (`preview/v8_calon/`). Trek TIDAK didengar oleh Claude; tag "flute" dari laman Mixkit, bukan disahkan dengan telinga.
- Belum: pengguna memilih trek; trek disunting ke 40 s; render MP4.

## v7 (permintaan pengguna: "tak best, cuba buat seruling romantik")
- Visual tidak berubah (sama seperti v5 yang diluluskan). Hanya `assets/audio/soundtrack.wav` diganti.
- `tools/music_seruling.py`: seruling buluh sintetik (bunyi nafas, vibrato lewat, scoop dan grace note) + petikan harp + pad lembut. E minor (rindu) → kord D → G major pada "bertemu" 30.1 s; nafas 29.5–30.1 s; pudar 36.8–40 s. Bunyi kertas kekal pada cue yang sama.
- Disimpan: v6 piano `assets/audio/soundtrack_v6_piano.wav`, v5 ambient `assets/audio/soundtrack_v5_ambient.wav`.
- Diukur: -16.0 LUFS, LRA 4.6, true peak -3.8 dBFS, 0 sampel clipping. Pic not seruling E5 = 658.6 Hz (sasaran 659.3). RMS: nafas -25.1 dBFS, kemuncak -16.1 dBFS (paling kuat).
- check: 0 error, 0 warning, 1 info.
- Belum: audio didengar oleh manusia; render MP4 v7 (menunggu kelulusan).

## v6 (permintaan pengguna: muzik romantik piano + strings lembut)
- Visual tidak berubah (sama seperti v5 yang diluluskan). Hanya `assets/audio/soundtrack.wav` diganti.
- `tools/music_romantic.py`: Eb major, 64 BPM; piano solo 0.1–7.6 s, strings masuk 7.6 s, penuh 15.1 s, bina 26.4 s, nafas 29.5–30.1 s, kemuncak pada "bertemu" 30.1 s, pudar 36.8–40 s. Bunyi kertas kekal pada cue yang sama.
- Muzik ambient v5 disimpan: `assets/audio/soundtrack_v5_ambient.wav` (dan `tools/music.py`).
- Diukur: -16.0 LUFS, LRA 4.0, true peak -1.5 dBFS, 0 sampel clipping. RMS: nafas -27.2 dBFS, kemuncak -17.7 dBFS (paling kuat).
- check: 0 error, 0 warning, 1 info.
- Belum: audio didengar oleh manusia; render MP4 v6 (menunggu kelulusan).

## Preview MP4 v5
- render -o renders/isteriku_preview_v5.mp4 (kualiti "looks", setempat), 2 min 25 s. H.264 1080x1920, 30 fps, 1200 frame, 40.000 s; AAC 48 kHz stereo; decode penuh tanpa ralat.
- 12 frame MP4 vs snapshot diluluskan (v2 untuk 0-33.5 s, v5 untuk penutup): beza 1.28-1.33/255.
- Audio: -16.0 LUFS, true peak -3.7 dBFS, 0 clipping; 22 cue SFX dalam ±0.14 s; tick nama pada 34.9 s.
- Gerakan: tiada beku (statik terpanjang 0.03 s). Amaran 404 non-blocking sama seperti v2.

## v5 (permintaan pengguna)
- Penutup: dua foto + "Untuk isteriku." + "— Hazwan Padzil" (muncul 34.9 s, dengan satu tick kertas).
- Audio: -16.0 LUFS, puncak -3.8 dBFS. check: 0 error, 0 warning.
- Watermark TikTok "@mutawwifhazwan" dalam foto kedua masih ada (belum diputuskan pengguna).

# v4

## v4 (permintaan pengguna)
- Dibuang juga "@mutawwifhazwan". Penutup kini: dua foto + "Untuk isteriku." sahaja.
- Satu SFX tick (kemunculan kredit, 34.9 s) hilang bersama teksnya; lain-lain audio sama: -16.0 LUFS, puncak -3.8 dBFS. check: 0 error, 0 warning.
- Nota: watermark TikTok "@mutawwifhazwan" asal dalam foto kedua masih kelihatan kecil di sudut foto (scene 2-4).

# v3

## v3 (permintaan pengguna)
- Dibuang baris kredit "Diadaptasi ke Bahasa Melayu daripada tulisan Sastrawan Santai (2026)". Penutup: "Untuk isteriku." + @mutawwifhazwan.
- Scene lain, masa dan audio tidak berubah (cue sama; -16.0 LUFS, puncak -3.8 dBFS). check: 0 error, 0 warning.
- Preview MP4 v2 disimpan; MP4 v3 belum dirender (menunggu kelulusan frame v3).

# v2 (frame diluluskan, preview MP4 dirender)

## Preview MP4 v2
- `npx hyperframes@0.10.36 render -o renders/isteriku_preview_v2.mp4` (kualiti lalai "looks", render setempat) — 2 min 24 s.
- ffprobe: H.264 1080x1920 yuv420p, 30 fps, 1200 frame, 40.000 s; AAC 48 kHz stereo. Decode penuh tanpa ralat.
- 11 frame MP4 vs snapshot v2 yang diluluskan: beza purata 1.28–1.33/255 (mampatan sahaja).
- Audio dalam MP4: -16.0 LUFS, true peak -3.7 dBFS, 0 clipping; SFX jatuh pada cue visual dalam ±0.12 s (hyperframes audio, onset).
- Gerakan: tiada tempoh beku (jangka statik terpanjang 0.03 s); lompatan terbesar = kertas ditarik keluar pada 22.3 s (disengajakan).
- Amaran render "404 Not Found" (non-blocking): semua aset yang dirujuk wujud dan frame sepadan; sumber 404 tidak dikenal pasti (kemungkinan favicon).
- Belum: audio didengar oleh manusia; kelancaran gerakan dinilai dengan mata.

## v2 (permintaan pengguna)
- Dibuang: "Dalam Bahasa Melayu, aku kata: “Aku rindu, nak jumpa.”" dan "Dalam Sastera Melayu, aku kata:" (Scene hook + persoalan v1).
- Video kini bermula terus dengan "“Aku sudah cuba segala ubat." (frame 0 = teks + foto, untuk thumbnail).
- Durasi kekal 40 s: masa baca setiap scene dipanjangkan (0–11, 11–22.5, 22.5–33.5, 33.5–40).
- Muzik: intro jarang 1 bar, pad dari bar 2, perkusi lembut dari 6.7 s; -16.0 LUFS, puncak -3.8 dBFS.
- check: 0 error, 0 warning, 1 info (pertindihan teks seketika semasa kertas ditarik keluar pada 22.3 s).

## v1 (asal)

## Keputusan kreatif
- Skrip: terjemahan Bahasa Melayu bagi teks "Sastrawan Santai, 2026" (asal Bahasa Indonesia). Tiada ayat baharu selain kredit penutup dan "Untuk isteriku." (tajuk topik).
- Flow: Hook (versi biasa) → Persoalan ("Dalam Sastera Melayu") → Penerangan (ubat, sibuk) → Contoh (mimpi, menulis) → Takeaway (bertemu) → Penutup.
- 2D sahaja (scrapbook: lapisan kertas + parallax kecil). Tiada 3D: gaya ini tidak memerlukannya.
- Teks di lajur kiri, foto di sebelahnya (kanan) — ikut safe-area 9:16 HyperFrames (x 120–888, y 288–1248; x ≤ 780 di bawah y 840).
- Bahagian bawah frame (y > 1250) sengaja kosong: kawasan caption/butang TikTok/Reels/Shorts.

## Diukur
- `hyperframes check`: 0 error, 0 warning, 1 info (garis bawah "rindu" menyentuh hujung huruf — disengajakan).
- Soundtrack: 40.0 s, -16.0 LUFS, peak -2.0 dBFS (ebur128). Audio TIDAK didengar; hanya diukur.

## Belum disahkan
- Kelancaran gerakan, sync audio-visual dan render MP4 (menunggu kelulusan frame).
