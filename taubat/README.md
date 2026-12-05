# Taubat Seorang Pendosa: edit (HyperFrames)

- Source: "Taubat Seorang Pendosa.mp4" (Google Drive): one continuous selfie take, 121.68 s, 1080×1920 after rotation, HEVC.
  Not committed and never overwritten. Working copies (ignored by git):
  - `footage_video.mp4`: H.264 CRF 18, no audio (`ffmpeg -i SRC -c:v libx264 -crf 18 -pix_fmt yuv420p -g 30 -an`)
  - `assets/voice_edit.wav`, `assets/music_muhasabah.wav`, `assets/mix.wav`
- `transcript_asal.json`: Whisper large-v3 on the original audio (word timestamps).
- `build_comp.py index.html` generates the composition. All times in the script are source times; `e()` maps them to edit time.

## Cuts (approved A)
Kept source ranges: 0.55–22.25 | 23.30–103.25 | 103.70–121.30. Edit length 119.25 s.
Cut points were taken from the voice envelope (Whisper timestamps were up to 0.3 s off around the pauses).
Gap 1 (22.25–23.30) also removes a ~0.3 s stumble between "kita nak" and "minta ampun".
Punch-in 1.10x after each cut, back to 1.00x at 27.32 ("Jadi tuan-tuan") and 111.18 ("Bahkan tuan-tuan").

## Text
- Full subtitles at the bottom (y 1470), keyword band at the top (sky), so neither covers the mouth.
- Spelling fixes: "tuan-tuan, puan-puan", "Jabal Rahmah", "Labbaik Allahumma Labbaik". The duplicated
  "Tak pernah buat" (a Whisper repeat, confirmed by a second pass) is shown once.
- Unclear words, confirmed in review: 89.12 "Bila Allah bagi hidayah"
  (heard "Nama"), 93.42 "kita rasa sebak" (heard "sebab"; sebak = sayu, hampir menangis). 97.38 drops the false start "Allah, Iblis,".

## Keyword beats (approved B)
B1 Jabal Rahmah tag + pointer, B2 arrow flips → LAGI LAYAK, B3 dot inside a growing ring → LEBIH LUAS,
B4 point badges 1/2, B5 heartbeat line → MASIH ADA IMAN, B6 ripples from the top → DIPANGGIL,
B7 fraying line → PUTUS HARAP (muted), B8 TAUBAT SEORANG PENDOSA → LEBIH NIKMAT.

## Audio
- `dfn.py`: DeepFilterNet3 (`fal/DeepFilterNet3` on Hugging Face, Apache-2.0; `model.safetensors` saved with
  `torch.save` as `checkpoints/model_120.ckpt.best` next to `config.ini`), `atten_lim_db=24`.
  With torchaudio ≥ 2.2, `df/io.py` needs its `from torchaudio.backend.common import AudioMetaData` line replaced.
  24 dB kept the words closest to the original in a Whisper re-check (36 dB changed more words).
  Noise floor (p5): −29.5 dB → −51.7 dB.
- Voice chain: highpass 90 Hz, compressor (−16 dB, 2:1), limiter, two-pass loudnorm −14 LUFS, then cut with 15 ms fades.
- Music: `music_muhasabah.py out.wav 119.25`: original slow pad (A minor, Am9–Fmaj7–Cadd9–Gsus2, one chord
  per ~7.4 s), sparse soft piano notes, long reverb; highpass 70 Hz, −3 dB at 250 Hz, −24 LUFS (v2: +4 dB on request; v1 was −28).
- Mix: voice (mono → stereo, −3 dB) + music, two-pass loudnorm to −14 LUFS / −1.5 dBTP → −13.9 LUFS, peak −2.3 dBFS.

## Preview
- `python3 sheet.py FRAMES_DIR ../preview/contact_sheet_taubat_v1.jpg` after
  `npx hyperframes@0.10.15 snapshot . --no-end --at 0.5,3.9,15.9,...` (21 frames: every beat, both cut seams, start, end).

## Final
- `npx hyperframes@0.10.15 render . -o ../preview/Taubat_Seorang_Pendosa_FINAL.mp4 --crf 18`: 1080×1920, 30 fps, 119.27 s, H.264 + AAC 48 kHz, −14.0 LUFS, peak −1.8 dBFS.
  Not committed (*.mp4 ignored). A lighter CRF 23 copy: `Taubat_Seorang_Pendosa_FINAL_ringan.mp4`.
