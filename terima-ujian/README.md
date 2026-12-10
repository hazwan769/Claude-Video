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

## Preview v1 render
- `renders/terima_ujian_preview_v1_raw.mp4`: HyperFrames output. Its stereo loudness was -11.6 LUFS, because the mono voice measured -14.6 LUFS and the same signal on both channels adds 3 dB.
- `renders/terima_ujian_preview_v1.mp4`: the same video (stream copy) with the audio lowered 2.5 dB, giving -14.1 LUFS and -3.6 dBTP. `_lite` is a CRF 23 copy for viewing.
- Checks: voice and music gains are 0.98 and 0.99 against the stems, sync lag is 0 ms. Whisper on the render (`transcript_edit.json`) has every word, and "dengan Allah" before C3 is kept.
- Open question at source 27.66–29.74: Whisper on that part alone hears "nak dapat sikit jawapan, hint-hint jawapan tu".
  That would make "hin-hin" a meaningful "hint-hint" rather than a stumble, and the caption "skema jawapan" possibly "sikit jawapan". The user is checking by ear.

## v2 (user feedback on v1)
- "Too many pause cuts, restore all speech": C1–C3 are reverted. The edit is one segment, source 0.00–74.20 (only the tail after the salam is trimmed). No punch-in.
- Captions: "hin-hin" is "hint-hint" and "skema jawapan" is correct (confirmed by the user). The "skema" at 32.20 is restored.
- "Music not audible": the drone and oud are raised one octave (D3/A3 instead of D2/A2, so phone speakers play them), and the lead is louder.
  Music is now -22.6 LUFS (v1: -29.7).
- "Voice feels far": new chain on DeepFilterNet 12 dB output: highpass 70 Hz, low shelf +3 dB at 200 Hz, +3 dB at 3.5 kHz, compressor (-22 dB, 3:1, 5/120 ms),
  limiter, loudnorm to -17 LUFS mono, which is -14.0 LUFS on stereo playback (pan c0 to both channels). Band share vs v1: 80–250 Hz +1.3 dB, 3–6 kHz +2.0 dB.
- v2 render: 74.20 s, -13.6 LUFS / -1.6 dBTP, gains voice 1.00 and music 1.00 vs stems, sync 0 ms. Whisper on the render (`transcript_edit.json`) hears "skema jawapan, hint-hint, jawapan itu". Differences from the original transcript are only ni/ini variants, "Kubak"/"Kumbak" and "umrah"/"murah".

## v3: violin music (user choice, replacing the Hijaz track)
- The user asked for a specific commercial track from Spotify. It cannot be downloaded (DRM, copyright), so an original violin piece was composed instead (not an imitation of that song).
- `music_violin.py`: maqam Kurd on D. Solo violin (additive bowed tone 1/k^1.2, legato glides, delayed 5.7 Hz vibrato, body resonances at 285/470/2900 Hz, bow noise) over a Kurd string pad (Dm, Eb, Dm, Cm, Bb, Gm, Eb, Dm) and a 3.4 s reverb. The last phrase ends on a held D at about 65.4 s and fades.
- `python3 music_violin.py raw.wav 74.2`, then EQ -3 dB at 2.2 kHz and loudnorm to -23 LUFS, giving `assets/music.wav` (-22.8 LUFS).
- v4: music lowered 4 dB at the user's request (loudnorm -27 LUFS, -26.8 measured), mixed the same way. Result -13.9 LUFS, -1.4 dBTP.
- v3 = v2 video (stream copy) with voice and music summed 1:1 (same as the HyperFrames mix), limiter at -1.5 dBTP. Result -13.6 LUFS, -1.5 dBTP, 74.2 s.
- Voice-only version for adding music in-app: `renders/terima_ujian_v2_tanpa_muzik.mp4` (-14.0 LUFS).

## Final for TikTok
- Safe zones: the captions moved from y 1430 to y 1215–1415, inset 70 px left and 150 px right, which keeps them clear of the bottom UI (about 420 px) and the right-side button column. All scrapbook graphics moved 40 px down, away from the top tab bar. Checked with a zone overlay on 8 frames.
- Render: `npx hyperframes@0.10.15 render . --sdr -q delivery`. The audio is then replaced with the v4 mix (voice + violin at -26.8 LUFS, limiter -1.5 dBTP), giving `renders/terima_ujian_tiktok_master.mp4` (20 Mbps, 185 MB).
- Upload file `renders/terima_ujian_tiktok_final.mp4`: x264 High@4.1, CRF 18, max 14 Mbps, bt709, 30 fps, GOP 60, AAC. 11.3 Mbps, 105 MB, 74.2 s, -13.9 LUFS, -1.4 dBTP.
