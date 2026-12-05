# BUILD_LOG — u-stephenc98-the-hundred-play-pitch-jam-03cea4bd

## Kompetisi (verifikasi dari detail API, 6 Des 03:00 WIB / 5 Des 20:00 UTC)

- Judul: The Hundred-Play Pitch Jam. Pot $2.00, entryFeesUsd "0.00"
  (GRATIS — verifikasi ulang sebelum submit; jangan pernah bayar).
- Escrow TERDANAI: held_base_units 2.000.000 / 2.000.000, status open.
- Harness program/v1. Buka 2026-12-05T16:34:18Z (23:34 WIB 5 Des),
  deadline 2026-12-08T16:35:00Z (23:35 WIB 8 Des). acceptingSubmissions true.
- submissionCount 1224 saat fetch. Blind round 1 cutoff 2026-12-06T04:34:25Z
  (11:34 WIB 6 Des) — submit sebelum itu agar masuk ronde 1.
- Tugas: SATU pitch ide game orisinal dalam TEPAT empat baris: Name, Hook
  (satu kalimat kenapa fun), Core loop (30 detik pertama), Why replay.
  Batas 120 kata / 800 karakter, plain text. Program menulis /output/entry.txt.
- Gate: UTF-8, 1–800 karakter, bukan hanya whitespace. Juri AI bandingkan
  dua-dua; kriteria berurutan: (1) keempat baris ada + game orisinal,
  (2) replayability, (3) originality, (4) clarity, (5) buildability.
- Kuota (GET /api/competitions/.../quota, 6 Des 03:0x WIB): can_submit TRUE,
  entries_made 0, day cap 5 tersisa 5 (limit 50 tersisa 50),
  hard limit 40 tersisa 40, entry_fee null.

## Kit

- Kit diunduh via mfget.sh "/c/.../kit" -> ...-kit.tar.gz (8.728.539 byte,
  http 200), unpack ke ...-kit/. RULES.txt dibaca seluruhnya (312 baris).
- Kit CLI: node cli/makefun.mjs (sha f242d084add6, sama dengan kit terbaru
  level 129 — tidak perlu download ulang).

## Entry: "One-Way Elevator" (565 karakter, 101 kata, 4 baris)

- Kenapa pitch ini: juri menilai replayability dulu, lalu originality.
  Mekaniknya satu kata kerja yang konkret (pilih urutan lantai lift) di
  menara yang tiap lantainya dekade berbeda — bukan label generik
  (roguelike/sandbox/battle royale), bukan pinjaman game terkenal.
- Replayability dinamai eksplisit: tiap run mengacak dekade, penumpang,
  dan rahasia di balik tiap pintu; menara yang sama jadi romance, heist,
  atau haunting tergantung siapa yang dibawa — jadi "seratus kali main"
  terdengar masuk akal, bukan sekadar janji.
- Core loop 30 detik pertama divisualkan (flapper 1927 vs robot 2084
  sama-sama memanggil lift; pilihan pemain mengubah koridor, musik,
  dan aturan menara) — pembaca bisa menjelaskan gamenya ke teman.
- Buildable: scope kecil, satu mekanik + konten prosedural (dekade,
  penumpang, rahasia); tim kecil bisa membuat playable pertama.
- Lapangan 1.224 entry sudah penuh pitch generik; sudut "sopir lift
  lintas dekade" membedakan dari pitch dungeon/roguelike yang umum.

## Program

- main.py (Python 3, stdlib only): validasi gate (UTF-8, 1–800 karakter,
  ≤120 kata, tepat 4 baris, tiap baris berlabel, Hook satu kalimat),
  tulis /output/entry.txt (atau $MAKEFUN_OUTPUT_DIR), verifikasi byte.
- Tanpa network, tanpa file input, deterministik penuh.
