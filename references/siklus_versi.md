# Siklus versi, pemadatan, dan pemeriksaan

## Penamaan dan susunan folder

- Satu versi = satu folder: `Proposal_vN/` berisi naskah (`.docx`/`.pdf`/sumber), `CATATAN_vN.md`, dan sesudah ditelaah `PERBAIKAN_vN_ke_vN+1.md`.
- Versi lama tidak pernah diubah. Bila versi dibuat di luar sesi (oleh pengguna sendiri atau alat lain), periksa dulu isinya sebelum menelaah.
- Folder yang berguna: `REFERENSI/` (PDF, nama berkas diawali nomor atau kunci sitasi), `MASUKAN_DOSEN/`, `DRAF/` (draf dari penulis akademik), `CEK_KUTIPAN/` (laporan dan PDF berstabilo per versi), `ARSIP/`.

## Menerapkan perubahan

- Ubah hanya yang sudah disetujui pengguna. Kalau pengguna memberi koreksi dengan jelas dan memintanya diterapkan, itu sudah izin.
- Bila naskah berasal dari berkas teks (Markdown, LaTeX, JS/JSON, HTML), pakai `scripts/terapkan_edit.py`: setiap pasangan (teks lama, teks baru) harus muncul tepat sekali; kalau tidak, tidak ada yang ditulis. Simpan skrip edit di folder versi supaya perubahan bisa ditelusuri.
- Bila naskah di Word/Google Docs dan tidak ada sumber teks, tulis daftar perubahan yang persis (kalimat lama → kalimat baru, beserta halaman) untuk diterapkan pengguna, atau gunakan alat dokumen yang tersedia.
- Ambil teks lama dari sumber, bukan dari PDF (PDF memotong baris dan tanda hubung). Hati-hati dengan karakter khusus: ², –, ×, ÷, ≈, kutip lengkung.

## Pemadatan bila melewati batas halaman

1. Cari baris pendek: sisa paragraf yang hanya beberapa kata. Memendekkan satu kalimat di paragraf itu sering menghemat satu baris.
2. Buang kalimat yang mengulang isi tabel, gambar, atau subbab lain ("Rinciannya ada pada Tabel 3.5." tepat sebelum tabel itu).
3. Gabungkan kalimat yang subjeknya sama.
4. Jangan membuang: kemunculan pertama sebuah sitasi (nomor rujukan bisa bergeser), alasan di balik sebuah angka, subjek kalimat, dan kata pembatas yang mengubah makna ("secara langsung", "hanya", "seluruhnya", "negatif", "belum").
5. Setelah memadatkan, baca ulang paragraf utuh: kata ganti dan rujukan balik ("hal ini", "peran itu") masih punya acuan?
6. Setiap saran tambahan isi harus disertai penyeimbang baris.

## Pemeriksaan setelah membangun

- `python scripts/cek_pdf.py naskah.pdf --maks 50 --wajib "kalimat baru" --dilarang "kalimat lama"`: halaman, perkiraan jumlah rujukan, string.
- Bandingkan karakter khusus antara sumber versi lama dan baru. Hilangnya ² atau – menandakan kerusakan pengodean.
- Untuk telaah versi kecil: bandingkan teks PDF lama dan baru per halaman, pastikan hanya tempat yang dimaksud yang berubah.
- Cek daftar isi, nomor tabel/gambar, dan halaman singkatan bila ada yang bergeser.

## Dokumen teknis pendamping

Untuk TA yang membangun sistem, rincian teknis (aturan, format data, protokol eksperimen) sering lebih panjang daripada yang muat di proposal. Simpan di dokumen pendamping (misalnya PRD atau protokol) yang diberi versi sendiri dan menyebut versi naskah pasangannya.
- Tandai setiap butir: sudah ada di naskah, masih menunggu persetujuan dosen, rincian tambahan yang tidak ada di naskah, atau menunggu keputusan penulis.
- Header yang mengklaim sebuah perubahan harus benar-benar diterapkan di badan; cek dengan pencarian.
- Saran yang tidak mengubah isi naskah (templat, kolom data, langkah teknis) dipindah ke dokumen ini supaya naskah tetap dalam batas halaman.
- Hentikan putaran telaah teks bila sisa keraguan hanya bisa dijawab oleh data atau percobaan nyata; katakan itu ke pengguna.
