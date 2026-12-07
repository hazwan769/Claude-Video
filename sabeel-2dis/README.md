# Sabeel 2 Disember + Wakaf: edit (HyperFrames)

Sources (Google Drive folder, not committed). H.264 1080x1920 30fps copies in `assets/` (ignored):
`sabeel.mp4` (Sabeel 2 Disember.mov), `agih.mp4` (VID-20261207-WA0070), `waqaf_talk.mp4` (VID_20261207_164123),
`kursi84.mp4` (VID-20261207-WA0085), `quran_rak.mp4` (VID-20261207-WA0081).

## Sequence (edit time | source)
| edit | source | |
|---|---|---|
| 0.000–20.667 | Sabeel 0.000–20.667 | edited Sabeel video, old song removed (muted) |
| 20.667–25.667 | WA0070 76.0–81.0 | wide, crowd at the masjid |
| 25.667–33.667 | WA0070 57.0–65.0 | team opens boxes |
| 33.667–37.667 | WA0070 87.5–91.5 | handing out packs |
| 37.667–71.967 | 164123 0.00–34.30 | Ustaz: waqf thanks (voice kept) |
| 71.967–83.837 | WA0085 0.00–11.87 | kursi, gate 84 |
| 83.837–94.337 | WA0081 0.00–10.50 | Quran on the shelf |
| 94.337–95.803 | Sabeel 20.667–22.133 | Sabeel's own "Terima Kasih" card, moved to the end |

## Audio
- `nasyid.py`: original nasyid-style instrumental, synthesized (no samples, no existing song). Maqam Hijaz on D, 84 BPM,
  maqsum on a synthesized daf, humming choir pad, ney-like melody; the melody rests during the talk.
  `python3 nasyid.py assets/nasyid_raw.wav 95.80 37.667 71.47`
- `mix.sh`: voice (highpass 80 Hz, compressor, two-pass loudnorm) + music ducked -14 dB under the voice → `assets/mix.wav`, -14 LUFS, peak -1 dB.
  Ambient sound of the B-roll clips is not used.

## v2 audio: Maher Zain, "Rahmatun Lil Alameen" (chorus)
- The original nasyid (v1) was rejected. The user supplied the song in the Drive folder (not committed; licensing is the user's responsibility).
- Excerpt: song 115.87-211.67 s, played straight through (no splices): chorus 2, the "Muhammad, Muhammad" chant, final chorus,
  ending after the line "ataita bissalami wal huda, Muhammad". Fade in 0.4 s, fade out 2.5 s, loudnorm -14.3 LUFS → `assets/music_mz_korus.wav`.
- `bash mix.sh music_mz_korus.wav 18`: ducked -18 dB under the talk (music about 18 LU below the voice). Mix -13.7 LUFS.
- Preview: `preview/sabeel_wakaf_preview_v2_maherzain.mp4` (not committed). Caption fix: "MAK AYAH, ABANG AKAK".

## Visuals
- `build_comp.py index.html`: captions (paper strip), cutout headlines "16 NASKHAH AL-QURAN" / "10 KURSI",
  analogy chain (GUNA / BACA links, then a PAHALA ribbon that runs past the frame edge, HINGGA AKHIRAT), section labels.
- Contact sheet: `preview/contact_sheet_v1.jpg` (`sheet.py <snapshot dir> <out>`). Audio previews: `preview/*.mp3`.

## Final (approved)
- `npx hyperframes@0.10.15 render . -o preview/sabeel_wakaf_FINAL.mp4 --quality delivery`, then remux `+faststart`:
  1080x1920 30fps H.264 High, 95.83 s, 248 MB, -13.7 LUFS, peak -1.0 dBFS.
- `preview/sabeel_wakaf_FINAL_sosial.mp4`: x264 slow CRF 21, maxrate 8M, AAC 192k, faststart: 89 MB.
- Neither MP4 is committed (`*.mp4` is ignored).
