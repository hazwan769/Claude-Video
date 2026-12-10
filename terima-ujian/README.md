# Terima Ujian: edit (HyperFrames, Scrapbook Documentary)

- Source: "Terima Ujian.mov" (Google Drive), 74.9 s, 4K HEVC HLG/Dolby Vision, portrait. Not committed and never modified.
- Working copy: `footage_copy.mp4` (not committed), made with an HLG to SDR tone-map (zscale + hable) at 1080x1920, 30 fps, H.264.
- `build_comp.py index.html` generates the composition: cuts, punch-ins, verbatim captions ("Quba'"), scrapbook graphics.
- Cuts (source time): keep 0.00–22.30, 22.76–29.08, 29.72–32.12, 33.52–74.20. Edit duration 71.70 s.
  - C1 pause after "jadi"; C2 "hin-hin"; C3 hanging "skema" + pause; C4 tail after the salam.
  - Punch-in 1.08x on segments 2 and 4 (covers each jump cut).
- `transcript_asal.json`: Whisper large-v3 (faster-whisper) on the original audio.
- `music_hijaz.py`: original synthesized instrumental, maqam Hijaz on D (drone, ney-like lead, oud-like plucks, reverb).
- Contact sheet: `../preview/terima_ujian_contact_sheet_v1.jpg` (`sheet.py`).

## Audio (preview v1)
- `dfn.py`: DeepFilterNet3 (Hugging Face `fal/DeepFilterNet3`, Apache-2.0; safetensors converted to `checkpoints/model_120.ckpt.best`), with a shim for newer torchaudio.
  - Tested 24 / 18 / 12 dB attenuation against Whisper. 24 dB and 18 dB changed words ("musim" to "muslim", "kunci ni" to "kongsi ini"). 12 dB only showed "ni"/"ini" variants, so 12 dB is used.
  - Noise floor (p5): -30.0 dB to -40.9 dB.
- Voice chain: highpass 90 Hz, compressor (-16 dB, 2:1), limiter, two-pass loudnorm. Result -14.6 LUFS, -1.5 dBTP, muxed into `footage_voiceclean.mp4` (video copied).
- Music: `python3 music_hijaz.py raw.wav 71.7`, then EQ -4 dB at 2.2 kHz and loudnorm to -30 LUFS, giving `assets/music.wav` (-29.7 LUFS).
- Build: `python3 build_comp.py index.html transcript_asal.json footage_voiceclean.mp4`, render: `npx hyperframes@0.10.15 render . --sdr -o renders/terima_ujian_preview_v1.mp4`.
