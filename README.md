# astronot-nulis

Skill Claude Code untuk menulis dan merevisi naskah akademik berbahasa Indonesia (proposal TA, skripsi, tesis, laporan) secara bertahap per versi: bangun versi, telaah dengan pemeriksa kutipan dan pembimbing kritis, verifikasi, laporkan, lalu putuskan.

## Pasang

1. Salin folder `astronot-nulis` ke salah satu tempat ini:
   - untuk semua proyek: `~/.claude/skills/astronot-nulis/` (Windows: `C:\Users\<nama>\.claude\skills\astronot-nulis\`);
   - untuk satu proyek saja: `<folder-proyek>/.claude/skills/astronot-nulis/`.
2. (Disarankan) salin isi folder `agents/` ke `<folder-proyek>/.claude/agents/`, lalu buka setiap berkas dan isi bagian bertanda `<!-- Sesuaikan: ... -->` (judul, folder naskah, folder rujukan, aturan kampus).
3. Pasang pymupdf untuk skrip: `pip install pymupdf`.
4. Buka Claude Code di folder proyek dan ketik `/astronot-nulis`, atau langsung minta misalnya "telaah naskahku versi 3" atau "bangun versi berikutnya".

## Mulai dari nol

Minta Claude: "pakai astronot-nulis, buatkan berkas konteks proyekku". Claude akan menanyakan judul, pembimbing, aturan kampus, letak naskah, dan letak PDF rujukan, lalu menyiapkan `CLAUDE.md` proyek.

## Isi

- `SKILL.md`: alur utama dan prinsip kerja.
- `references/`: siklus versi dan pemadatan halaman, gaya tulisan, templat, pelajaran dari kesalahan.
- `agents/`: definisi subagen pemeriksa-kutipan, pembimbing-kritis, penulis-akademik, cari-referensi.
- `scripts/`: `cek_pdf.py` (cek halaman dan string), `terapkan_edit.py` (ganti teks persis, aman), `stabilo_kutipan.py` (stabilo kalimat sumber di salinan PDF).

Semua skrip bisa diuji dengan menjalankannya tanpa argumen (`python cek_pdf.py`, `python terapkan_edit.py`) atau `python stabilo_kutipan.py --uji`.

## Catatan

Naskah tetap tanggung jawab penulis. Contoh kalimat dari Claude adalah bahan; tulis ulang dengan gayamu sendiri, dan baca sendiri sumber yang kamu kutip.

## Lisensi

MIT. Lihat berkas `LICENSE`.
