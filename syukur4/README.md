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
- Next after frame approval: voice loudness to -14 LUFS (+ noise check), original calm music bed, MP4 preview render.
