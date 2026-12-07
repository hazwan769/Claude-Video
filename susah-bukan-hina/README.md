# Susah bukan tanda Hina: edit (HyperFrames)

- Source: "Susah bukan tanda Hina.mp4" (Google Drive), 61.09 s, one continuous selfie take (HEVC, rotated to 1080x1920). Not committed; the original is untouched.
- Cut: source 0.50-59.50 only (head silence and the falling camera at the end removed). Edit = 59.00 s, edit time = source - 0.50.
- Working copy: H.264 CRF 17 `footage_voiceclean.mp4` (video from the trim, audio = cleaned voice below).
- `transcript_asal.json`: Whisper large-v3 on the original. `transcript_edit.json`: on the cleaned, trimmed voice. Captions write "tuan-tuan puan-puan" (confirmed by the speaker; Whisper heard "perempuan").
- `build_comp.py index.html` generates the composition: captions, (b) location tag + Kaabah arrow, (c)/(g) punch-ins 1.08x,
  (d) broken-equation SUSAH/HINA, SENANG/MULIA, (e) IMAN rises / UJIAN sinks and gets heavier around a KITA baseline,
  (f) stacked list of hardships, (g) the tag on that list flips HINA -> DIPILIH.
- Contact sheet: `../preview/susah-bukan-hina_contact_v1.jpg` (`sheet.py`, frames from `hyperframes snapshot`).

## Audio
- Voice was -24.8 LUFS (no mic). `dfn.py`: DeepFilterNet3 (weights from Hugging Face `fal/DeepFilterNet3`, safetensors saved as `checkpoints/model_120.ckpt.best`), `atten_lim_db=24`. Noise floor p5 -31.5 dB -> -54 dB.
- Then `highpass 90 Hz, EQ -2 dB @250 Hz, +3 dB @3 kHz, acompressor (-24 dB, 3:1, makeup 4), alimiter`, two-pass `loudnorm` -14 LUFS, +1.6 dB and limiter: -14.6 LUFS.
- Music: `music_sad.py` synthesizes an original sad, calm pad (A minor, Am9-Fmaj9-Dm9-Esus4, slow descending bell line, long reverb). `python3 music_sad.py raw.wav 59.0`, then EQ -4 dB @2.2 kHz and loudnorm -29 LUFS -> `assets/music_sad.wav` (not committed).

## v2: TikTok / Reels / Shorts
- Every word and graphic sits inside the safe area all three apps leave clear on 1080x1920: y 288-1248, x 120-888 (x 120-780 below y 840, TikTok's action rail). The safe-zone opt-outs were removed, so `hyperframes check` verifies it: 0 `outside_safe_zone`.
- Bottom captions end at y 1245 and are centred on x 450; top captions start at y 304. Blocks B, C and D/E were redrawn to fit: B is one centred column (SUSAH/HINA, then SENANG/MULIA), C has its KITA baseline at y 1000, D/E spans y 722-1215.
- Hook on frame 0 (also the cover): "SUSAH BUKAN / BERMAKNA HINA", quoted from the speaker (16.76 s source), 0-6.95 s. Inside the Reels 3:4 grid crop.
- Contact sheet: `../preview/susah-bukan-hina_contact_v2.jpg` (`sheet.py ... --safe` outlines the safe area).

## Preview render v1
- `npx hyperframes@0.10.15 render . -o renders/susah-bukan-hina_preview_v1.mp4 --fps 30 --quality looks --keyframe-interval 2`
- Output: H.264 High 1080x1920 30 fps yuv420p, AAC 48 kHz stereo, 59.00 s, 16.7 Mb/s (124 MB), -14.5 LUFS, peak -3.3 dBTP. Not committed (*.mp4 ignored).
- Light review copy: `../preview/susah-bukan-hina_preview_v1_ringan.mp4` (CRF 23, 33 MB, audio copied).

## Final (approved)
- `npx hyperframes@0.10.15 render . -o renders/susah-bukan-hina_FINAL.mp4 --fps 30 --quality delivery --keyframe-interval 2`
- H.264 High 1080x1920 30 fps yuv420p, AAC 48 kHz stereo, 59.00 s, 19.4 Mb/s (143 MB), -14.5 LUFS, peak -3.3 dBTP. Full decode check passed. Not committed (*.mp4 ignored).
