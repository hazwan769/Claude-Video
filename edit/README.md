# Tips Berdoa: edit (HyperFrames)

- Source: "Tips Berdoa .mp4" (Google Drive). Not committed. Put an H.264 copy at `edit/footage_copy.mp4`.
- `build_comp.py index.html` generates the composition (cut points, captions, the "besar-besar" animation, location tag).
- Cuts (source time): 1.86–2.80, 3.60–12.30, 12.86–56.11. Edit duration 52.89 s.
- Punch-in 1.10x only on the second segment (covers both jump cuts).
- `transcript_asal.json`: Whisper (large-v3) on the original. `transcript_edit.json`: on the cut audio.
- Contact sheet: `../preview/contact_sheet_v1.jpg`

## v2: audio
- Voice: `highpass=f=80, acompressor(threshold -16 dB, ratio 2), alimiter`, then two-pass `loudnorm` to -14 LUFS / -1.5 dBTP (was -19.4 LUFS). The audio is muxed into `footage_voiceboost.mp4` (video stream copied).
- Music: `music.py` synthesizes an original calm ambient pad (D major, Dmaj9-Bm9-Gmaj7-Asus2, soft bell notes, reverb), EQ -4 dB at 2.2 kHz, -30 LUFS. File `assets/music_calm.wav` (not committed: `python3 music.py raw.wav 52.89` + the ffmpeg EQ/loudnorm step).
