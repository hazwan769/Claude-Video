# Isteriku — Rindu (HyperFrames, 9:16, 40 s) · v1

Motion ad 100% (text-led, tiada VO). Gaya: Scrapbook Documentary (kertas hangat, cetakan foto bertepi koyak, pita, garis marker).

## Struktur
- `index.html` — root composition (1080x1920, 40 s): hanya scene host + audio.
- `compositions/` — 1 fail setiap scene (`s1-hook` … `s6-penutup`) + `paper-bg` (latar kertas sepanjang video).
- `assets/` — font OFL setempat (Inter, Lora, Caveat), `vendor/gsap.min.js`, tekstur kertas (dijana), `photos/` (foto anda), `audio/soundtrack.wav` (dijana).
- `tools/build.py` — SUMBER teks, masa & kedudukan. Edit di sini, kemudian `python3 tools/build.py`.
- `tools/music.py` — soundtrack ambient asal (v1–v5) + SFX prosedural; membaca `cues.json`.
- `tools/music_stock.py` — v8 (aktif): trek berlesen "Forever Love" (Ahjay Stelino, Mixkit Stock Music Free License) disunting ke 40 s pada bar (kemuncak pada "bertemu" 30.1 s, penamat asal lagu di hujung) + SFX yang sama. Fail sumber `assets/audio/stock/mixkit_38_forever_love.mp3` (muat turun dari https://assets.mixkit.co/music/38/38.mp3; tidak di-commit).
- `tools/music_seruling.py` — v7: seruling buluh + petikan harp + pad lembut (E minor → G major pada "bertemu" 30.1 s) + SFX yang sama.
- `tools/music_romantic.py` — v6: piano + strings lembut (Eb major, 64 BPM, kemuncak pada "bertemu" 30.1 s) + SFX yang sama.
- `tools/gen_paper.py` — tekstur kertas (seeded). `tools/sheet.py` — label snapshot + contact sheet.
- `source/rujukan_teks_asal.jpg` — tangkapan skrin teks asal (rujukan sahaja, tidak dipaparkan dalam video).

## Bina semula
```
python3 tools/gen_paper.py
python3 tools/build.py
python3 tools/music.py
# v8 (Forever Love, aktif; terus tulis soundtrack.wav pada -16 LUFS):
python3 tools/music_stock.py
# v7 (seruling):
python3 tools/music_seruling.py
ffmpeg -y -i assets/audio/soundtrack_seruling_raw.wav -af "volume=-2.8dB" -c:a pcm_s16le assets/audio/soundtrack.wav   # -16 LUFS, peak -3.8 dBFS
# v6 (piano + strings): python3 tools/music_romantic.py && ffmpeg -y -i assets/audio/soundtrack_romantic_raw.wav -af "volume=-0.5dB" -c:a pcm_s16le assets/audio/soundtrack.wav
# v2–v5 (ambient): python3 tools/music.py && ffmpeg -y -i assets/audio/soundtrack_raw.wav -af "volume=-2.75dB" -c:a pcm_s16le assets/audio/soundtrack.wav
npx --yes hyperframes@0.10.36 check
npx --yes hyperframes@0.10.36 snapshot --at 0,1.2,4.3,6,10,15,17.75,20.5,25.5,29.5,34,36.2,39.5 --no-end -o preview/v1/raw
python3 tools/sheet.py preview/v1
```
Render MP4 (hanya selepas frame diluluskan): `npx --yes hyperframes@0.10.36 render`.

## Git
Repo ini public: `assets/photos/`, `source/`, `preview/` dan audio TIDAK di-commit. Simpan salinan sendiri.
