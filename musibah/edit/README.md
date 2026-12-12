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
