# Tips Berdoa: edit (HyperFrames)

- Source: "Tips Berdoa .mp4" (Google Drive). Not committed. Put an H.264 copy at `edit/footage_copy.mp4`.
- `build_comp.py index.html` generates the composition (cut points, captions, the "besar-besar" animation, location tag).
- Cuts (source time): 1.86–2.80, 3.60–12.30, 12.86–56.11. Edit duration 52.89 s.
- Punch-in 1.10x only on the second segment (covers both jump cuts).
- `transcript_asal.json`: Whisper (large-v3) on the original. `transcript_edit.json`: on the cut audio.
- Contact sheet: `../preview/contact_sheet_v1.jpg`

## v2: audio
- Voice: `highpass=f=80, acompressor(threshold -16 dB, ratio 2), alimiter`, then two-pass `loudnorm` to -14 LUFS / -1.5 dBTP (was -19.4 LUFS). The audio is muxed into `footage_voiceboost.mp4` (video stream copied).
- Music: `music.py` synthesizes an original calm ambient pad (D major, Dmaj9-Bm9-Gmaj7-Asus2, soft bell notes, reverb), EQ -4 dB at 2.2 kHz, -30 LUFS. File `assets/music_calm.wav` (not committed: `python3 music.py raw.wav 52.89` + the ffmpeg EQ/loudnorm step).

## v3: noise reduction
- The noise is low-frequency rumble (20–500 Hz), almost as loud as the voice in that band, so the v2 boost raised it too.
- `dfn.py`: DeepFilterNet3 (weights from Hugging Face `fal/DeepFilterNet3`, Apache-2.0, safetensors converted to `checkpoints/model_120.ckpt.best`), `atten_lim_db=24`.
  The 30 dB setting and spectral gating (`denoise.py`, noisereduce) changed a few words in the Whisper check; 24 dB was closest to the original.
- Then the same chain as v2 (highpass 90 Hz, compressor, limiter, loudnorm) + 1 dB: -14.0 LUFS, peak -3.5 dBFS. Muxed into `footage_voiceclean.mp4`.
- Noise floor (p5): v2 -23 dB → v3 -41 dB.
