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
