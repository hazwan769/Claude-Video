# Syukur 4 Perkara: edit (HyperFrames, Scrapbook Documentary)

- Source: "Syukur 4 Perkara.mp4" (Google Drive), 91.56 s, HEVC portrait. Not committed.
  Working copy: `footage_copy.mp4` (H.264 1080x1920, rotation applied); the original is never modified.
- `transcript_asal.json`: Whisper large-v3 on the original. The speaker confirmed the uncertain phrases:
  "yang pertama" (55 s, kept as spoken), "tuan-tuan, puan-puan", "kayu-kayan".
- Approved cuts (source time): 0.95–52.50, 52.95–74.70, 75.60–89.90; edit 87.60 s + 1.50 s end card = 89.10 s.
  The "saya ulang sekali lagi" section is kept, footage only.
- `build_comp.py index.html` generates the composition: captions, nested-card stack (4 blessings),
  photo cutout (still from src 66.6 s), "Masjid Nabawi" label, punch-in 1.00→1.06 on the last segment,
  freeze-frame polaroid end card (src 89.87 s).
- `assets/photo_cutout.jpg`, `assets/end_freeze.jpg`: stills from the footage itself (no outside images).
- Frame preview: `preview/contact_sheet_v1.jpg` (`sheet.py`), close-ups in `preview/frames_v1/`.

## Audio (final render)
- Noise: strong low-frequency room rumble; speech only ~5 dB above the floor.
- `dfn.py`: DeepFilterNet3 (weights from Hugging Face `fal/DeepFilterNet3`, Apache-2.0, safetensors saved as `checkpoints/model_120.ckpt.best`), `atten_lim_db=24`. Floor p5 -33.6 dB -> -56.5 dB.
- Chain: `highpass=f=90, acompressor(threshold -16 dB, ratio 2), alimiter(0.9)`, two-pass `loudnorm` to -14 LUFS, +1.2 dB -> -14.0 LUFS, peak -3.3 dBFS. Muxed into `footage_voiceclean.mp4` (video stream copied; not committed).
- Music: `python3 music.py raw.wav 89.10`, then `equalizer=f=2200:g=-4, loudnorm I=-30` -> `assets/music_calm.wav` (original synthesized pad, not committed).
- Render: `npx hyperframes@0.10.15 render -q delivery -o renders/syukur_4_perkara_final.mp4`.

## v2: selawat restored, music audible
- The v1 "pause" cuts (src 52.50–52.95, 74.70–75.60) and tail cut (89.90) removed spoken selawat: Whisper wrote only "SAW"
  and left the rest as a word gap. Energy check (50 ms RMS on the denoised voice) shows speech in those gaps (-26 to -37 dB vs floor -55 dB),
  and the last selawat runs to src ~90.35.
- Now one continuous segment, src 0.95–90.60 (89.65 s) + 1.5 s end card = 91.15 s. End freeze: src 90.57 (smile after the selawat).
- Music was -30 LUFS (~25 dB under the voice, inaudible on phones). Now: music normalized to -19 LUFS, then
  `sidechaincompress(threshold 0.08, ratio 2.5, attack 60, release 800)` keyed by the voice: ~13 dB under the voice while he speaks, ~4 dB up in gaps.
- Rule for next edits: never cut a Whisper word gap without checking the audio energy there.
