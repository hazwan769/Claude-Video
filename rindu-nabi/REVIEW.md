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

---

# REVIEW · v2 (frame checkpoint, no video rendered)

## Changes from v1 (requested)
1. **VO**: take 1 now ends after "...berada di sisinya" (source 24.55 s, 0.12 s fade). Take 2's "Di dunia dan di akhirat" starts at film 23.35 s (source 1.35 s), the same pause as before. Pause levels measured: take 1 around its last line -30/-32 dB (background voice), take 2 -37 dB (clean room tone).
2. **Music**: original calm ambient bed in code (`tools/gen_music.py`): soft pad, chords change on the scene boundaries (Bm add9, Gmaj7, Em9, Gmaj9, D/F#, Bm7, A add9, Gmaj7, Dmaj9), sparse harp-like notes only in voice pauses, synthetic hall reverb, no percussion. Energy: 16% under 150 Hz, 80% 150-500 Hz, ~0.3% at 1-2 kHz and nothing above 2 kHz, so it stays out of the speech-clarity band.
3. **Calligraphy**: "مولد الحبيب" removed (connected components inside its box only; main strokes and "صل الله عليه وسلم" kept). S4 and the end card use `kaligrafi-muhammad-cutout-v2.png`.
4. **CTA proposal** on the end card: "Perbanyakkan selawat, / kongsikan rindu ini." (edit in `compositions/s6-akhirat.html`).
5. S6 timing follows take 2: the camera tilts up during the pause (24.3-25.3 s) and "di akhirat" lands at 25.2 s. End card from 27.1 s; CTA on screen ≥ 2.1 s.

## Measured (simulated mix in numpy/ffmpeg, same gains, fades and duck points; not a render)
- Mix: -16.9 LUFS integrated, true peak -1.5 dBTP. VO alone -16.4 LUFS. Music ducked -28.0 LUFS.
- Voice above music while speaking: 15.9 / 15.9 / 17.5 / 12.6 dB (sampled phrases). Music alone in the pauses: about -24 to -26 dB RMS.
- `hyperframes check`: ok, 0 errors, audio section 0 findings. Same 3 warnings as v1 (kept, see above).

## Not checked yet
- The rendered MP4: decoding, A/V sync, the take join and the music fades as actually played. Audio is measured, not heard.

## Licence (owner says: no licence, keep the files)
Licensed replacements, if wanted later: calligraphy set from an OFL Arabic font (e.g. Amiri or Aref Ruqaa) in gold; Masjid an-Nabawi as a code-drawn silhouette illustration (labelled "Ilustrasi"); the desert card replaced by the code-drawn dunes already in the film.
