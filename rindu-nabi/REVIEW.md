# REVIEW · v1 (frame checkpoint, no video rendered)

## Creative calls
- Direction: "Simple B-Roll Story" in Motion mode. One continuous code-drawn night world (sky to dunes) is the thread, and the supplied images enter as B-roll cards. The VO is the clock: every word appears on screen as it is spoken.
- 2D only (SVG/HTML + GSAP). No 3D: the assets are flat stills and the style is story-first, so no flat effect is labelled as 3D.
- Flow (Awareness–Edutainment): Hook/Question (S1–S2) → Explanation "Ubat rindu itu adalah jumpa" (S3) → Instruction/example (S4) → Promise (S5) → Takeaway (S6).
- Temporary theme (no brand supplied): navy night, gold #e2bf74, cream #f6eedb; Playfair Display + Inter.
- Images are labelled: "ILUSTRASI" (desert illustration) and "Masjid an-Nabawi, Madinah" (photo).

## Measured / checked
- `hyperframes check`: ok, 0 errors. 3 warnings kept:
  - `outside_safe_zone` #s2-title at 8.33 s: only during its exit whip (moving up out of frame).
  - `line_unread` "yang tidak bertepi" 1.00 s and "yang paling dalam" 0.77 s: the words follow the VO and the next phrase starts straight after, so they cannot hold longer without drifting from the voice.
- Snapshots: 22 frames + review sheets (scene beats, 5 seam strips, phone width 360 px).
- VO: transcribed with Whisper large-v3 (local). The first 1.9 s were checked and contain no speech (Whisper hallucinated "Terima kasih kerana menonton!" over noise, a known artefact). VO loudness measured: -19.1 LUFS, peak -4.3 dBFS; +2.5 dB in the mix (≈ -16.6 LUFS, peak ≈ -1.8 dBFS, estimated, not yet measured on a render).

## Not checked yet
- Motion smoothness, audio/visual sync and the rendered MP4: pending frame approval.
- Audio was measured, not heard.

## Weakest shot
- S2/S5 images are low resolution (365×547 and 739×415). They are kept small in cards (max ≈1.5× upscale). They will still look softer than the vector graphics.
