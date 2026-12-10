# Terima Ujian: edit (HyperFrames)

- Source: "Terima Ujian.mov" (Google Drive, 74.9 s, 4K HEVC 60fps, portrait). Not committed; the original is never modified.
- Working copy: `footage_copy.mov` (1080x1920, 30fps, H.264). Cleaned audio muxed into `footage_voiceclean.mp4` (video stream copied).
- `build_comp.py index.html` generates the composition. Caption/animation times are written in SOURCE time and mapped by `e()`.
- Approved cuts (source time): 6.40–6.78 "ok,", 22.22–22.80 pause, 32.06–33.56 "skema" + pause, 67.28–67.92 "ok,", tail after 74.30.
  "Hint hint" (29.22) is kept: intentional, not a slip. Edit duration 71.20 s.
- Punch-in 1.10x on segments 2 and 4 so every jump cut changes framing.
- Location tag "Di Quba'" (speaker's words, spelling confirmed by the user).
- 6 Playful Vector Explainer scenes (cream cards, navy 6 px outline, coral/teal/sun palette) in the sky area, inside the Reels/Shorts/TikTok safe zone:
  1 exam paper + answer key held by the question-setter, 2 closer = clearer (teacher, then a glowing arch: a symbol, no figure), 3 megaphone muted,
  4 two outcomes (friend sad / enemy glad), 5 one trusted person, heartbeat calms, 6 recap of the three points.
- Audio: `dfn.py` DeepFilterNet3 (HF `fal/DeepFilterNet3`, Apache-2.0, safetensors converted to `checkpoints/model_120.ckpt.best`), atten_lim 24 dB,
  then highpass 90 Hz, compressor 2:1, limiter, two-pass loudnorm. Voice -19.8 → -14.7 LUFS; noise floor (p5) -28.8 → -40.4 dB.
- Music: `music_sad.py` synthesizes an original sad instrumental (D minor, 60 bpm, string pad + soft piano, reverb), EQ -4 dB @ 2.2 kHz, -29 LUFS:
  `python3 music_sad.py raw.wav 71.20`, then `ffmpeg -i raw.wav -af "equalizer=f=2200:t=q:w=1:g=-4,loudnorm=I=-29:TP=-6:LRA=11" assets/music_sad.wav`.
- `transcript_asal.json`: Whisper large-v3 on the original.
- Contact sheet: `../preview/terima-ujian/contact_sheet_v1.jpg` (`sheet.py`).
