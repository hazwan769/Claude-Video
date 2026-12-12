# REVIEW — v2 (frame checkpoint, belum render MP4)

## v2 (permintaan pengguna)
- Dibuang: "Dalam Bahasa Melayu, aku kata: “Aku rindu, nak jumpa.”" dan "Dalam Sastera Melayu, aku kata:" (Scene hook + persoalan v1).
- Video kini bermula terus dengan "“Aku sudah cuba segala ubat." (frame 0 = teks + foto, untuk thumbnail).
- Durasi kekal 40 s: masa baca setiap scene dipanjangkan (0–11, 11–22.5, 22.5–33.5, 33.5–40).
- Muzik: intro jarang 1 bar, pad dari bar 2, perkusi lembut dari 6.7 s; -16.0 LUFS, puncak -3.8 dBFS.
- check: 0 error, 0 warning, 1 info (pertindihan teks seketika semasa kertas ditarik keluar pada 22.3 s).

## v1 (asal)

## Keputusan kreatif
- Skrip: terjemahan Bahasa Melayu bagi teks "Sastrawan Santai, 2026" (asal Bahasa Indonesia). Tiada ayat baharu selain kredit penutup dan "Untuk isteriku." (tajuk topik).
- Flow: Hook (versi biasa) → Persoalan ("Dalam Sastera Melayu") → Penerangan (ubat, sibuk) → Contoh (mimpi, menulis) → Takeaway (bertemu) → Penutup.
- 2D sahaja (scrapbook: lapisan kertas + parallax kecil). Tiada 3D: gaya ini tidak memerlukannya.
- Teks di lajur kiri, foto di sebelahnya (kanan) — ikut safe-area 9:16 HyperFrames (x 120–888, y 288–1248; x ≤ 780 di bawah y 840).
- Bahagian bawah frame (y > 1250) sengaja kosong: kawasan caption/butang TikTok/Reels/Shorts.

## Diukur
- `hyperframes check`: 0 error, 0 warning, 1 info (garis bawah "rindu" menyentuh hujung huruf — disengajakan).
- Soundtrack: 40.0 s, -16.0 LUFS, peak -2.0 dBFS (ebur128). Audio TIDAK didengar; hanya diukur.

## Belum disahkan
- Kelancaran gerakan, sync audio-visual dan render MP4 (menunggu kelulusan frame).
