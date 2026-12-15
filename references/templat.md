# Templat

## Berkas konteks proyek (`00_KONTEKS.md` atau `CLAUDE.md`)

```
# <Judul TA>: panduan untuk Claude

## Proyek dalam satu paragraf
<masalah, apa yang dibangun/diteliti, cara evaluasi>

## Orang dan perannya
<pembimbing, penguji, cara mereka memberi masukan (rapat, WA, berkas)>

## Aturan kampus
<gaya sitasi, batas halaman, templat, bahasa>

## Sumber kebenaran
- Naskah terbaru: <path>
- Dokumen teknis pendamping: <path>
- Rujukan: <folder>, peta kunci → berkas: <path>

## Keputusan yang sudah final
- <tanggal> <keputusan> (<oleh siapa>)

## Keadaan saat ini (entri terbaru di atas)
**<tanggal> (vN):** <apa yang berubah, keputusan baru, yang masih dugaan>

## Pekerjaan tertunda
- <…>
```

## `CATATAN_vN.md`

```
# Catatan vN (<tanggal>)

Dibangun dari salinan vN-1: <halaman> halaman, <rujukan> rujukan. Dasar perubahan:
`vN-1/PERBAIKAN_vN-1_ke_vN.md`. vN-1 tidak diubah.

## Perubahan
1. <bagian, halaman>: <perubahan singkat>.

## Verifikasi
<string baru ada, string lama hilang, jumlah halaman>

## Masih menunggu
<keputusan pengguna/dosen, data yang belum ada>
```

## `PERBAIKAN_vN_ke_vN+1.md`

```
# Perbaikan vN → vN+1 (<tanggal>)

Dasar: laporan cek kutipan vN dan telaah pembimbing kritis vN. Semua butir sudah dicocokkan
ke naskah dan sumbernya.

## Hasil singkat
- Cek kutipan: a COCOK, b TANPA PDF, c bermasalah.
- Telaah: <siap/belum diserahkan>, <jumlah> butir wajib.

## Wajib
**W1. <lokasi>.** <masalah dan buktinya>. Rumusan pengganti: "<…>". Dampak halaman: <…>.

## Saran
**S1. <lokasi>.** <rumusan>. Penyeimbang baris: <kalimat yang dibuang>.

Tidak diambil: <saran> karena <alasan>.

## Pertanyaan sidang baru
1. <pertanyaan> (<arah jawaban>)

## Menunggu keputusan penulis
- <…>
```

## Prompt pemeriksa kutipan (versi dengan perubahan kecil)

```
Periksa kutipan <naskah vN> (<path PDF>; PDF sumber di <folder>, peta kunci di <path>).
vN hanya mengubah: <daftar tempat>.
(a) Bandingkan teks PDF vN-1 dan vN; pastikan hanya tempat itu yang berubah.
(b) Periksa kalimat bersitasi di paragraf yang berubah dan satu paragraf di sekitarnya.
(c) Klaim yang teksnya tidak berubah: bawa status dari laporan vN-1 (<path>).
Tulis laporan dan PDF berstabilo di <folder>/vN/. Jangan ubah naskah atau PDF asli.
Kembalikan jumlah klaim per status dan setiap temuan bukan COCOK beserta halaman.
```

## Prompt pembimbing kritis

```
Telaah <naskah vN> (<path>) seperti dosen penguji. Perubahan dari vN-1 ada di <CATATAN>.
Fokus: 1. Apakah perbaikan sudah benar dan tidak menimbulkan kontradiksi baru.
2. Konsistensi antarbab dan dengan dokumen pendamping. 3. Apakah masih ada butir wajib
sebelum diserahkan. Batas halaman <N>; setiap saran tambahan harus disertai penyeimbang baris.
Pisahkan yang sudah dicek (dengan halaman) dari dugaan. Hanya membaca.
Kembalikan: putusan, butir wajib, saran (lokasi + rumusan + dampak halaman), 3–5 pertanyaan sidang.
```

## Pertanyaan sidang

Setiap telaah menghasilkan 3–5 pertanyaan yang mungkin diajukan penguji, masing-masing dengan arah jawaban satu kalimat. Pola yang sering muncul:
- "Apa bedanya pendekatanmu dengan pembanding X?"
- "Apakah bagian Y sudah diuji, atau baru rencana?" (jawab jujur)
- "Aturan penilaian kamu tetapkan sendiri; apa yang mencegahmu melonggarkannya?"
- "Tunjukkan perhitungan angka Z dan alasannya."
- "Kalau hasilnya ternyata buruk, apa yang tetap bisa disimpulkan?"

## Pesan ke dosen (WA)

Banyak dosen membaca lewat ponsel dan tidak sempat membuka berkas. Tulis teks biasa tanpa format, pendek dan sopan, satu pokok per pesan. Sebutkan apa yang berubah sejak pertemuan terakhir dan keputusan apa yang diminta, dengan pilihan yang jelas.
