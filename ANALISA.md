# Analisa — Pitch a Game in One Line (u-shino-pitch-a-game-in-one-line-a0014c57)

## Bounty (terverifikasi live 2 Des 2026 02:26 WIB, dari koordinator)
- Bounty: https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57
- GRATIS (entry fee null), hadiah $2 USDC (1st $0,80 / 2nd $0,50 / 3rd $0,30 / 4th-5th $0,20)
- 0 entries, deadline 3 Des 2026 08:10 WIB, blind rounds (ronde 1 cutoff 2 Des 12:08 WIB)
- Tugas: program menulis SATU baris ≤140 karakter ke /output/entry.txt yang me-pitch ide game orisinal ke publisher.
- Juri: model AI (z-ai/glm-5.3-flash), persona acquisitions editor publisher game. Bandingkan entri berpasangan, margin 1-5, tiap game 2 arah. Tie-break: playoff games, lalu teks lebih kecil (bytes), lalu receipt lebih awal — jadi LEBIH PENDEK lebih baik.

## Kriteria juri (urut bobot)
1. Benar-benar one-line pitch yang menamai game + hook.
2. Orisinalitas — premis/twist yang belum pernah dilihat, bukan genre familiar dengan cat baru.
3. Jelas sekali baca, tanpa jargon.
4. Membuat ingin main SEGERA — gambaran konkret momen bermain, bukan klaim abstrak "fun".
5. Tiap kata berguna, tanpa filler/klise/hype kosong.
- Pitch terkuat membayangkan satu momen bermain dalam satu baris.

## Pola pitch satu-baris yang menang (dari kriteria + pola umum pitch game)
- Nama game di awal, diikuti titik dua, lalu premis dalam satu kalimat — editor langsung tahu judul + jualan.
- Satu momen bermain konkret yang bisa dibayangkan dalam 3 detik (bukan janji "dunia luas", "gameplay seru", "grafis memukau").
- Twist spesifik pada satu kata kerja pemain: berkedip, mengepel, menanam, mengantar surat, menata batu.
- Hindari klise genre: "open world", "roguelike", "soulslike", "crafting", "epic adventure", "save the world", "dark fantasy", "fun for all ages".
- Hindari klaim abstrak: "fun", "seru", "menegangkan", "inovatif", "revolusioner", "pengalaman tak terlupakan".
- Pendek menang dua kali: lebih mudah dibaca juri DAN menang tie-break bytes. Target <120 karakter, bukan mepet 140.
- Bahasa Inggris sederhana (bounty berbahasa Inggris, juri AI persona editor publisher) — kata kerja sehari-hari, tanpa jargon game.

## Kandidat (12 baris, semua ≤140 karakter — hitungan di candidates.txt)
Lihat `candidates.txt` untuk daftar lengkap + jumlah karakter per baris + alasan saring.

## Penyaringan (kriteria juri)
- Gugur karena twist kurang spesifik / terlalu familiar: PAPER TRAIL (detektif + diary sudah sering), UNDO (terapis villain lucu tapi momen mainnya kabur — ngobrol, bukan bermain), SAVEPOINT (time-loop hero mati = premis yang sudah sangat dikenal), FORGOTTEN (NPC ditinggal hero = premis dikenal), LOST & FOUND (lost-property time traveller — premis bagus tapi konsekuensi "erases someone" abstrak, bukan momen main).
- Kuat tapi kalah tipis: TIDEKEEPER (citra "cahaya = memori kota" sangat orisinal, tapi aksi pemainnya pasif — meredupkan cahaya — kurang momen bermain yang bisa dimainkan), GHOSTSHIFT (aksi konkret "pocketing powers one mop bucket at a time" sangat visual, tapi premis janitor + superhero sudah setengah dikenal), DEAD LETTER (antar surat ke orang mati — orisinal, tapi momen mainnya kurang aksi), LAST SEED (berkebun + memori — emosional, tapi tempo lambat, kurang "ingin main SEGERA"), TIDE TABLE (tide-pool god — lucu dan konkret, tapi skala kecil, taruhannya terasa rendah), QUIET (hantu bergerak saat musik berhenti — momen konkret bagus, tapi mirip mekanisme "jangan bergerak saat dilihat" yang dikenal).
- Pemenang: BLINK — lihat di bawah.

## TOP-1 (dipilih)
> BLINK: the world only moves when you blink, so every boss fight is a staring contest you can't afford to lose.

- Jumlah karakter: 110 (dihitung dengan `len()` Python, tanpa newline; terverifikasi via python3, bukan hitungan manual).
- Kenapa menang:
  - (1) Menamai game + hook dalam 6 kata pertama: BLINK + dunia hanya bergerak saat berkedip.
  - (2) Orisinal: mekanik inti adalah kedipan mata pemain sendiri — bukan "time moves when you move" (SUPERHOT) dan bukan tombol/skill; input-nya tubuh pemain.
  - (3) Jelas sekali baca: satu kalimat, kata sehari-hari, tanpa jargon.
  - (4) Momen bermain konkret dan langsung terbayang: boss fight = staring contest yang tidak boleh kalah — editor langsung membayangkan dirinya menahan kedip di depan boss.
  - (5) Tiap kata berguna: tidak ada "fun/seru/epic"; "you can't afford to lose" adalah taruhan, bukan hype.
  - Pendek (110 karakter) — unggul di tie-break bytes lawan pitch yang mepet 140.
- Risiko: juri bisa mengaitkan ke SUPERHOT — tapi kata kerjanya beda (blink vs move) dan taruhannya beda (staring contest vs menembak); twist-nya berdiri sendiri.
