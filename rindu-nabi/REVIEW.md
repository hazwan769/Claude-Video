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

---

# Preview MP4 · v2 (rendered after frame approval of v2, CTA A)

File: `renders/rindu-nabi_preview_v2.mp4`. Rendered locally with `hyperframes render --fps 30 --quality looks --strict` (HyperFrames 0.10.15, screenshot capture, software GPU, 1 min 54 s). No cloud render.

## Verified on the file
- ffprobe: H.264 yuv420p 1080×1920, 30/1 fps, 900 frames, 30.000 s; AAC 48 kHz stereo, 30.000 s; 9.4 MB.
- Full decode with ffmpeg: no errors.
- Loudness: -17.0 LUFS integrated, LRA 5.9 LU, true peak -1.6 dBTP (simulation predicted -16.9 / -1.5).
- A/V placement: rendered audio cross-correlated with the planned voice track: 0 ms offset, correlation 0.97–0.99, for take 1 (S1, S4, S5) and take 2 (both phrases). The words therefore land on the visual cues the composition was timed to.
- Music present in the pauses (about -23 dB RMS), -34 dB in the 0.5 s gap at the take join, fades to -52 dB in the last 0.15 s.
- 24 frames from the MP4 vs the approved v2 snapshots: PSNR 40.8–44.1 dB (compression differences only).
- Motion across all 900 frames: still stretches over 1 s only at 25.9–27.1 s (the "di akhirat" hold) and 28.9–30.0 s (the final CTA hold), both intended. The largest frame-to-frame changes fall on the planned transitions (8.3 s whip, 9.33 s punch-in, 10.87 s light flood, 23.1–23.2 s tilt to the dunes).

## Not verified
- Listening: the audio was measured, not heard (take join, music feel, background noise elsewhere in take 1).
- Playback on an actual phone and inside the TikTok/Reels/Shorts apps.

## v3 (frame review pending)

What changed from v2. The approved v2 MP4 is kept at renders/rindu-nabi_preview_v2.mp4.
- **Music:** new original "mendayu" piece, made in code by `tools/gen_music_v3.py`.
  - G harmonic minor with a Hijaz colour: a ney-like flute with scoops and slow vibrato over a slowly swelling string pad.
  - The flute phrases sit in the pauses of the voice.
  - It ends on G major.
  - The file is assets/audio/music_mendayu_original_v3.mp3 (−22.3 LUFS, peak −11.9 dBFS). The v2 music file is kept.
  - Ducking points are unchanged.
- **End card:** adds the plain text line "Hazwan Padzil" (Inter 400, 32 px, cream at 78 %, y 1062), held for about 2.1 s.
  - To make room, the CTA cues come 0.05–0.1 s earlier (cta1 at 4.50, cta2 at 4.60, name at 4.64, all scene-local).
- **Frames:** preview/v3: 24 frames on 4 pages. Only #23 and #24 changed (frame #23 is now at 28.3 s so the name is fully in).
- **Audio preview** (not a video): preview/v3/audio/.
  - Simulated mix: −17.2 LUFS, sample peak −2.0 dBFS, 0 clipped samples.
  - Voice is about 14–20 dB above the ducked music in each phrase (measured).
- **Check:** passes. The warnings are the same three as v2; the end-card line has no warning.
- **Not done:** no MP4 v3 yet (waiting for frame approval). I measured the audio but have not listened to it.
- **Note:** a background star sits on the "a" of "Padzil" in the end frames. It is the same seeded star field as v2, which also touches "Perbanyakkan".

### v3b: quieter music (audio only, frames same as v3)
The owner's v3 feedback was "tak suka muzik ni bunyi macam ganggu voice" (doesn't like the music, it sounds like it interferes with the voice). Changes in `tools/gen_music_v4.py`, output assets/audio/music_mendayu_original_v4.mp3 (−23.3 LUFS):
- The flute plays only in the two long pauses and on the end card, and stops at least 0.5 s before the voice comes back.
- The pad is softer and darker (low-pass at 900 Hz, no tremolo or swell).
- The reverb is shorter (RT 2.4 s).
- The music has about 0 % of its energy in the 1–4 kHz speech band.
- The music ducks to 0.28 under the voice (was 0.38).
- Simulated mix: −17.3 LUFS, peak −2.1 dBFS, 0 clipped samples. Voice is 18.6–22.9 dB above the music in each phrase (v3: 14–20 dB).
- The v3 music file is kept. Measured only; not listened to.

### MP4 v3 (frames v3 approved, music v3b)
renders/rindu-nabi_preview_v3.mp4. Quality "looks", rendered locally in 1 min 56 s.
- **Format:** H.264 1080×1920, 30 fps, 900 frames, 30.000 s; AAC 48 kHz stereo; 9.4 MB. 0 decode errors.
- **Loudness:** −17.1 LUFS, peak −1.9 dBFS.
- **Audio vs simulated v3b mix:** offset 0 ms, correlation 0.999 at 2 s, 12 s and 24 s.
- **Frames vs approved v3 snapshots:** PSNR 40.8–44.1 dB at 0, 9, 14.4, 23.7, 28.3 and 29.6 s.
- **Not done:** audio measured, not listened to. Not watched in a phone player. The final "delivery"-quality export waits for separate approval.

## FINAL export (approved by the owner)
renders/rindu-nabi_FINAL_v3.mp4. Quality "delivery", rendered locally in 1 min 54 s.
- **Format:** H.264 High, yuv420p, 1080×1920, 30 fps, 900 frames, 30.000 s; AAC-LC 48 kHz stereo; 11.6 MB.
- **Checks:** 0 decode errors. −17.1 LUFS, peak −1.9 dBFS.
- **Audio:** bit-identical to the approved MP4 v3 preview.
- **Picture vs the preview:** PSNR 53.4 dB average, 50.8 dB minimum.
- **Picture vs the approved v3 snapshots:** PSNR 40.8–44.1 dB.
- **sha256 prefix:** a5f01617a7765a3d.
- **Not done:** audio measured, not listened to. Not watched in a phone player.
- **Licence:** the images still have no licence (the owner chose to keep them). See the licence note above before publishing.
