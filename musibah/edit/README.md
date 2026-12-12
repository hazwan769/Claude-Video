# 3 Peringkat Musibah: edit (HyperFrames)

- Sumber: "3 Peringkat Musibah.mov" (Google Drive), 98.9 s, HEVC 10-bit HLG potret 4K. Tidak di-commit, tidak diubah.
- Salinan kerja (tidak di-commit): HLG -> SDR BT.709 (zscale npl=100 + tonemap hable), 1296x2304, 30 fps, H.264 CRF 16,
  dengan audio bersih -> `edit/footage_voiceclean.mp4`.
- Audio: DeepFilterNet3 (`../../edit/dfn.py`, atten 24 dB), kemudian highpass 90 Hz, compressor, limiter, loudnorm -14 LUFS (peak -1.5 dBFS).
  Lantai bunyi (p5) -36.5 -> -46.4 dB. Semakan Whisper pada audio bersih: ayat sama. -> `edit/voice_clean.wav`.
- Muzik: `../../edit/music.py raw.wav 88.43` + EQ -4 dB @2.2 kHz + loudnorm -30 LUFS -> `edit/assets/music_calm.wav`.
- `edl.py`: potongan (masa sumber). Jeda >= 0.7 s dipendekkan ke 0.36 s; ayat "Dan di sini berlakunya peperangan Badar" (73.36-76.44) dibuang atas permintaan. Edit 88.43 s.
- `build_comp.py index.html`: kapsyen, zoom bergilir 1.00/1.10 (tutup jump cut), punch-in perlahan (H), tag lokasi, grafik C-L.
- `sheet.py`: contact sheet dari `hyperframes snapshot --keep`. Hasil: `../preview/contact_sheet_v1.jpg`.

## Preview v1 (render)
- `npx hyperframes@0.10.15 render -o ../preview/3_Peringkat_Musibah_preview_v1.mp4 --fps 30 --sdr` (6 min). Fail MP4 tidak di-commit (.gitignore).
- 1080x1920, 30 fps, H.264 + AAC stereo 48 kHz, 88.43 s. Kekuatan -12.0 LUFS, peak -1.1 dBFS.
- Semakan Whisper pada audio render (`transcript_edit.json`): semua ayat ada mengikut urutan, ayat "Dan di sini berlakunya peperangan Badar" tiada.
  Baris "Dan kita kena check diri kita" pada 58.56 s ialah halusinasi Whisper; transkripsi semula segmen 56.5-61.3 s memberi "...tiga kategori, dan kita sama-sama muhasabah diri".

## Preview v2
- Atas permintaan (elak percanggahan fakta tentang lokasi peperangan): "Di tempat peperangan Badar" di pembukaan (asal 4.06-6.66) dibuang bersama kapsyennya.
  Pembukaan kini: "Sekarang saya berada di Jabal Malaikat" -> "Saya nak kongsi hari ni". Tag lokasi "Jabal Malaikat, Badar" kekal.
- Edit 86.35 s. Render `../preview/3_Peringkat_Musibah_preview_v2.mp4` (-11.9 LUFS, peak -1.0 dBFS).
- Whisper pada audio v2 (`transcript_edit_v2.json`): "Badar" hanya tinggal dalam "tentera Badar" (67.1 s dan 76.3 s); tiada lagi "peperangan Badar" atau "di sini berlakunya".

## Preview v3
- Potongan pembukaan dianjak ke 4.32 s (asal): v2 memotong pada 4.06 s dan hilang suku kata "-kat" (4.12-4.23), jadi terdengar "Malaik".
  Disahkan: transkripsi output render berbunyi "...berada di Jabal Malaikat" -> "Saya nak kongsi hari ni".
- Edit 86.61 s. Render `../preview/3_Peringkat_Musibah_preview_v3.mp4` (-11.9 LUFS, peak -1.1 dBFS).

## v4: muzik muhasabah
- `music_muhasabah.py voice_clean.wav out.wav`: trek asli baharu (tiada sampel). D minor, perlahan: drone rendah, pad gelap
  (Dm9-Bbmaj7-Gm7-Asus4-...-Dm), not piano lembut yang jarang dan menurun, reverb panjang. Piano berehat semasa
  "kita sama-sama muhasabah diri ... peringkat yang mana" (edit 56.2-61.8 s). Ducking 6 dB bila suara aktif (dibina semula dari EDL).
- Aras: gain tetap ke -28 LUFS (bukan loudnorm dinamik, supaya ducking kekal), peak -14.5 dBFS -> `assets/music_muhasabah.wav` (tidak di-commit).
- Render `../preview/3_Peringkat_Musibah_preview_v4.mp4`: 86.63 s, keseluruhan -11.9 LUFS, peak -1.1 dBFS.
  Dalam jeda ucapan (edit 56.98-57.30) muzik +3.6 dB lebih jelas berbanding v3 (-28.0 vs -31.6 dB RMS); ketika bercakap ia diduck 6 dB.

## v5: muzik boleh didengar di telefon
- v4: 77% tenaga muzik < 200 Hz (drone D1, pad rendah, lowpass 1.9 kHz), jadi hampir tidak kedengaran di speaker telefon.
- v5: pad dan piano naik satu oktaf, drone dibuang, high-pass 150 Hz, lowpass 6 kHz, piano lebih jelas, ducking 5 dB, aras -22 LUFS (peak -10.4 dBFS).
  Spektrum muzik: 92% dalam 200-1000 Hz.
- Render `../preview/3_Peringkat_Musibah_preview_v5.mp4`: -12.0 LUFS, peak -1.2 dBFS. Muzik >200 Hz dalam jeda: v4 -35.3 -> v5 -22.9 dB RMS.
  Whisper pada 52.5-62 s (bahagian muhasabah) masih membaca ucapan dengan betul di atas muzik.

## Pilihan muzik berlesen (selepas v5: "tak best lagunya")
- Pixabay menyekat akses automatik; calon dari Incompetech (Kevin MacLeod), lesen CC BY 4.0 (percuma, WAJIB kredit).
- `music_track.py track.mp3 offset voice_clean.wav out.wav -22 [voice_edit.wav]`: potong ikut EDL, fade in 1.5 s / out 3.5 s,
  compressor lembut, duck 5 dB di bawah suara, gain tetap ke -22 LUFS.
- Preview ringkas 720p (audio dicampur di luar HyperFrames, suara selari 0 ms dengan render v5), dalam `../preview/`:
  1. `pilihan_muzik_1_immersed.mp4`: "Immersed" (piano + strings), dari 0 s.
  2. `pilihan_muzik_2_promises.mp4`: "Promises to Keep" (piano solo), dari 0 s.
  3. `pilihan_muzik_3_rumination.mp4`: "Rumination" (piano + orkestra), dari 40 s (45 s pertama hampir senyap).
- Kredit (tampal dalam caption/description):
  "<Tajuk>" Kevin MacLeod (incompetech.com) / Licensed under Creative Commons: By Attribution 4.0 / http://creativecommons.org/licenses/by/4.0/

## FINAL (muzik "Immersed")
- `assets/music_immersed.wav` = `music_track.py Immersed.mp3 0 voice_clean.wav ... -22`. Master render HyperFrames (CRF 16, -12.0 LUFS).
- Fail upload `../3_Peringkat_Musibah_FINAL.mp4` (tidak di-commit):
  `ffmpeg -i master.mp4 -c:v libx264 -preset slow -crf 21 -maxrate 6M -bufsize 12M -profile:v high -level 4.1 -pix_fmt yuv420p -g 60
   -af loudnorm=I=-14:TP=-1.5 (dua laluan, linear) -c:a aac -b:a 192k -movflags +faststart`
- Hasil: 1080x1920, 30 fps, H.264 High ~4.0 Mbps, AAC 192k stereo, 86.63 s, 44 MB, -13.9 LUFS, peak -3.2 dBFS.
- Kredit muzik wajib: `../CAPTION_KREDIT.txt`.
