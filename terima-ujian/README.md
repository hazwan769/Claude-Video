# Terima Ujian: edit (HyperFrames)

- Source: "Terima Ujian.mov" (Google Drive), 74.90 s, 4K HEVC 60 fps, HDR (HLG / Dolby Vision 8.4), one continuous shot at Masjid Quba'. The original is untouched.
- Working copy (not committed): tone-mapped to SDR (zscale + tonemap=mobius), 1216x2160 30 fps H.264, with the clean voice muxed in as `footage_voiceclean.mp4`.
- `build_comp.py index.html assets/voice_clean.wav` generates the composition. Word times snap to real speech onsets (Whisper ran ~0.1-0.3 s early here). The styling lives in `style.css`.
- `timeline.json` lists the segments and caption times (edit vs source).

## Approved edit (Step 1)
- Cuts (source time): C1 22.60-23.06, C3 33.36-33.60, C4 tail after 74.40. C2 ("hint-hint") is kept. Edit duration: 73.70 s.
- Punch-in 1.12x / 1.00x alternates at 12.00, 23.06 (C1), 33.60 (C3), 41.05, 56.61, 67.47 (all quiet points).
- Visuals (Toy & material 3D, on a frosted stage card over the blurred footage):
  V1 "Masjid Quba'" tag · V2 exam / answer-scheme analogy (tip 1, ends at "dengan Allah"; V2b has no animation) ·
  V3 bubble broadcast to a crowd · V4 two possibilities A/B (friend sad, enemy happy) · V5 bubble to ONE trusted person, restless heart calmed by advice · V6 recap 1-2-3.
- Captions use the speaker's own words.

## Audio
- Voice: DeepFilterNet3 (`atten_lim_db=24`, weights from Hugging Face `fal/DeepFilterNet3`, Apache-2.0), then highpass 90 Hz, compressor 2:1, limiter, and two-pass loudnorm. Result: -14.7 LUFS; noise floor (p5) goes from -28.8 to -40.5 dB.
  A Whisper check on the clean voice matches the original wording and confirms "hint-hint". Note: Whisper hallucinates when the audio starts exactly on a word; skip 0.5 s when checking.
- Music: `music_arab.py` synthesizes an original piece (no samples) in maqam Hijaz on D, ~56 bpm: soft drone, oud (Karplus-Strong) and a breathy ney with glides. Then highpass 55 Hz, -4 dB at 2.2 kHz, and -30 LUFS, written to `assets/music_arab.wav` (not committed).

## Preview
- Frame approval contact sheet: `../preview/terima_ujian_contact_sheet_v1.jpg`; close-up: `../preview/terima_ujian_detail_v1.jpg`.
