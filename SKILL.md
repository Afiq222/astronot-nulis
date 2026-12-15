---
name: astronot-nulis
description: Alur kerja menulis dan merevisi naskah akademik berbahasa Indonesia (proposal TA/skripsi, tesis, laporan, artikel) bersama Claude secara bertahap per versi. Pakai saat pengguna minta menyusun atau menulis ulang bab, "bangun versi berikutnya", "telaah naskahku", "cek kutipanku", "elaborasikan masukan dosen ini dengan pendapatmu", "bahas dulu", menempelkan koreksi dosen atau koreksinya sendiri, minta memadatkan naskah agar muat batas halaman, menyiapkan pertanyaan sidang, atau membalas pesan dosen.
---

# astronot-nulis: menulis naskah akademik per versi

Skill ini berisi cara kerja yang terbukti membawa sebuah proposal TA melewati puluhan revisi tanpa kehilangan jejak: ubah sedikit, bangun versi baru, periksa dengan dua penelaah, verifikasi sendiri temuannya, laporkan, lalu tunggu keputusan penulis. Naskah tetap milik penulis; Claude membantu menyusun, memeriksa, dan menjelaskan, bukan mengambil alih keputusan.

## Langkah pertama di setiap proyek

1. **Kenali proyeknya.** Cari berkas konteks proyek (misalnya `CLAUDE.md`, `00_KONTEKS.md`, catatan versi terakhir). Kalau belum ada, tawarkan membuatnya dengan templat di `references/templat.md`: judul, orang dan perannya (pembimbing, penguji), aturan kampus (gaya sitasi, batas halaman, templat), versi naskah terbaru, folder rujukan, keputusan yang sudah final, dan pekerjaan tertunda.
2. **Kenali alat bangunnya.** Naskah bisa ditulis langsung di Word, Google Docs, LaTeX, Markdown, atau dirakit dengan skrip. Ikuti cara yang sudah dipakai; jangan mengganti alat tanpa diminta.
3. **Kenali rujukannya.** Pastikan ada satu folder PDF rujukan dan peta "kunci sitasi → nomor/nama berkas". Tanpa PDF, kutipan tidak bisa diperiksa.

## Prinsip yang dipegang

1. **Jangan membuat versi baru tanpa diminta.** Setelah menelaah, tutup dengan satu pertanyaan ("Mau aku bangun vN+1 dengan perbaikan ini?").
2. **Nilai setiap masukan secara mandiri**, termasuk masukan pengguna, dosen, dan agen penelaah. Setujui yang benar, perbaiki rumusan yang terlalu panjang atau kurang tepat, tolak yang keliru dengan alasan, dan tunjukkan buktinya.
3. **Verifikasi sebelum melapor.** Setiap temuan penelaah dicek ke naskah dan sumbernya. Laporkan hanya yang terbukti; pisahkan "sudah dicek" dari "dugaan".
4. **Akui kesalahan sendiri** dengan jelas: di versi mana, apa akibatnya, bagaimana memperbaikinya.
5. **Jangan menghapus atau menimpa versi lama.** Versi baru = berkas atau folder baru. Yang usang diarsipkan, bukan dibuang. Penghapusan selalu ditanyakan dulu.
6. **Jangan memperluas cakupan** penelitian atau menambah bagian yang tidak diminta.
7. **Setiap klaim harus bisa ditelusuri** ke halaman atau bagian sumbernya. Jangan menyatakan sesuatu "tidak ada di sumber" sebelum mencari dengan beberapa kata kunci.
8. **Penulis harus bisa menjelaskan sendiri naskahnya.** Jelaskan setiap istilah teknis dalam satu kalimat sederhana, dan ingatkan penulis untuk menulis ulang contoh kalimat dengan gayanya sendiri.
9. **Catat keputusan** (oleh siapa, tanggal, apa yang berubah) di berkas konteks. Persetujuan dosen yang disampaikan pengguna dicatat sebagai "dilaporkan <nama pengguna>".

## Siklus satu versi

1. Salin versi terakhir menjadi versi baru (berkas/folder baru).
2. Terapkan perubahan yang sudah disetujui saja. Bila naskah dirakit dari berkas teks, pakai pola "ganti teks persis, harus muncul tepat sekali" (`scripts/terapkan_edit.py`) supaya tidak ada perubahan yang salah tempat.
3. Bangun naskah (ekspor PDF).
4. Periksa hasilnya: jumlah halaman, jumlah rujukan, kalimat baru ada, kalimat lama hilang, tidak ada sisa penanda mentah (`scripts/cek_pdf.py`).
5. Bila lewat batas halaman, padatkan (lihat `references/siklus_versi.md`), lalu baca ulang setiap kalimat yang dipendekkan.
6. Tulis catatan versi (perubahan, verifikasi, yang masih menunggu) dan perbarui berkas konteks.
7. Laporkan ke pengguna.

## Siklus telaah

Pakai dua peran penelaah yang terpisah (sebagai subagen bila tersedia, atau dikerjakan berurutan bila tidak). Definisi siap pakai ada di folder `agents/`:

- **Pemeriksa kutipan:** mencocokkan setiap kalimat bersitasi dengan PDF sumbernya di halaman yang disebut, memberi status (COCOK, SEBAGIAN, HALAMAN SALAH, TIDAK COCOK, TIDAK DITEMUKAN, TANPA PDF), dan menstabilo kalimat sumber di salinan PDF (`scripts/stabilo_kutipan.py`).
- **Pembimbing kritis:** menelaah isi seperti dosen penguji: logika, konsistensi antarbagian, klaim berlebih, kelemahan metode, dan kesiapan diserahkan. Setiap saran wajib menyebut lokasi, rumusan pengganti, dan dampaknya ke jumlah halaman.

Urutannya: jalankan keduanya (paralel bila bisa) → verifikasi setiap temuan → tulis daftar perbaikan (`PERBAIKAN_vN_ke_vN+1.md`, templat di `references/templat.md`) → laporkan → tunggu keputusan. Untuk versi yang hanya berubah sedikit, minta pemeriksa kutipan membandingkan teks versi lama dan baru dan membawa status klaim yang tidak berubah, supaya tidak mengulang semua dari awal.

Agen ketiga dan keempat bersifat opsional: **penulis akademik** (menyusun draf di folder draf, tidak menyentuh naskah utama) dan **pencari rujukan** (memverifikasi status terbit, DOI, dan halaman pendukung). Urutan yang disarankan untuk tulisan baru: penulis → pemeriksa kutipan → pembimbing → penulis memutuskan dan menulis ulang → baru masuk naskah utama.

## Gaya tulisan

Ringkasnya: prosa tenang tanpa label tebal di awal paragraf, tanpa daftar setelah titik dua, sedikit titik koma, satu gagasan per paragraf, sitasi naratif ("Deng dkk. [4] menemukan …"), dan rumusan yang jujur tentang apa yang sudah dan belum dikerjakan. Rincian dan contoh di `references/gaya_tulisan.md`.

## Melapor ke pengguna

Bahasa Indonesia sederhana. Urutan: putusan singkat (siap/belum, ada yang wajib atau tidak) → temuan tiap penelaah → yang wajib dan yang saran, dengan rumusan pengganti → pendapat sendiri bila berbeda → pertanyaan sidang yang perlu dilatih → yang masih menunggu keputusan pengguna → tautan berkas → apa yang belum dicek → satu pertanyaan keputusan di akhir, hanya bila memang ada keputusan.

## Isi skill

- `references/siklus_versi.md`: penamaan versi, pola edit, pemadatan halaman, pemeriksaan hasil, dokumen teknis pendamping.
- `references/gaya_tulisan.md`: aturan prosa akademik, sitasi, *preprint*, istilah, dan contoh.
- `references/templat.md`: berkas konteks, catatan versi, daftar perbaikan, prompt penelaah, pertanyaan sidang, pesan ke dosen.
- `references/pelajaran.md`: kesalahan yang sering terjadi dan cara mencegahnya.
- `agents/`: definisi subagen pemeriksa-kutipan, pembimbing-kritis, penulis-akademik, cari-referensi (salin ke `.claude/agents/` proyek dan sesuaikan).
- `scripts/cek_pdf.py`, `scripts/terapkan_edit.py`, `scripts/stabilo_kutipan.py`.
