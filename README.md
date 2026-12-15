# astronot-nulis 🚀✍️

> 📦 Bagian dari kumpulan [**astronot**](https://github.com/Afiq222/astronot): 5 skill Claude Code buat pejuang skripsi, TA, dan tesis.

Skill [Claude Code](https://docs.claude.com/en/docs/claude-code) buat **nulis dan revisi naskah akademik berbahasa Indonesia** (proposal TA, skripsi, tesis, laporan, artikel) secara bertahap per versi, tanpa kehilangan jejak.

Skill ini lahir dari revisi proposal TA yang tembus puluhan versi. Polanya terbukti: ubah sedikit, bangun versi baru, periksa pakai dua penelaah, cek sendiri temuannya, laporkan, lalu kamu yang mutusin.

## Buat apa?

- Revisi bolak-balik sama dosen tapi bingung versi mana yang terbaru dan apa yang udah berubah.
- Takut ada kutipan yang meleset atau klaim yang kelewat berani.
- Naskah mentok batas halaman dan tiap tambahan kalimat bikin luber.
- Pengen Claude bantu, tapi **naskah tetap punyamu**: Claude nyusun, meriksa, dan ngejelasin, bukan ngambil alih keputusan.

## Cara kerjanya

```
 masukan dosen / koreksimu
          │
          ▼
 ┌─────────────────┐   kamu setuju?   ┌──────────────────┐
 │ daftar perbaikan│ ───────────────▶ │ bangun versi N+1 │
 └─────────────────┘                  └────────┬─────────┘
          ▲                                    │ cek halaman, kalimat baru/lama
          │                                    ▼
 ┌─────────────────┐                  ┌──────────────────┐
 │ verifikasi tiap │ ◀─────────────── │ telaah 2 peran:  │
 │ temuan ke berkas│                  │ cek kutipan +    │
 └─────────────────┘                  │ pembimbing kritis│
                                      └──────────────────┘
```

1. **Berkas konteks proyek.** Di awal, Claude bikin (atau baca) berkas konteks: judul, pembimbing, aturan kampus, letak naskah dan PDF rujukan, keputusan yang udah final.
2. **Satu versi = satu folder baru.** Versi lama nggak pernah diubah atau dihapus.
3. **Perubahan diterapkan persis.** Kalau naskahmu berbasis teks (Markdown/LaTeX/dll.), `terapkan_edit.py` mengganti kalimat lama → baru dan menolak kalau kalimatnya nggak ketemu tepat sekali.
4. **Cek hasil build.** `cek_pdf.py` ngecek jumlah halaman, kalimat baru ada, kalimat lama hilang, dan sisa penanda mentah.
5. **Kepanjangan?** Ada aturan memadatkan yang aman: buang kalimat yang mengulang tabel, rapikan baris pendek, tapi jangan buang alasan sebuah angka atau kata pembatas kayak "hanya" dan "belum".
6. **Telaah dua peran.** *Pemeriksa kutipan* mencocokkan tiap kalimat bersitasi dengan PDF-nya. *Pembimbing kritis* menelaah kayak dosen penguji. Keduanya bisa jalan paralel sebagai subagen.
7. **Claude cek ulang temuan penelaah** sebelum dilaporin, karena penelaah juga bisa salah.
8. **Laporan ke kamu**: putusan siap/belum, yang wajib vs saran (lengkap dengan kalimat pengganti dan dampak halamannya), pertanyaan sidang yang perlu dilatih, dan satu pertanyaan keputusan.

## Contoh ngobrol

- "Pakai astronot-nulis, bikinin berkas konteks proyekku."
- "Ini masukan dosenku, elaborasikan dengan pendapatmu."
- "Telaah naskahku versi 5."
- "Bangun versi 6 dengan perbaikan itu."
- "Naskahku 52 halaman, padatkan jadi 50 tanpa ngubah isi."

## Isi repo

| Berkas | Isi |
|---|---|
| `SKILL.md` | Alur utama dan prinsip kerja |
| `references/siklus_versi.md` | Penamaan versi, pola edit, pemadatan halaman, dokumen teknis pendamping |
| `references/gaya_tulisan.md` | Gaya akademik yang nggak "kerasa AI", aturan sitasi dan *preprint* |
| `references/templat.md` | Berkas konteks, catatan versi, daftar perbaikan, prompt penelaah, pesan ke dosen |
| `references/pelajaran.md` | Kesalahan yang pernah kejadian dan cara nyegahnya |
| `agents/` | Subagen `pemeriksa-kutipan`, `pembimbing-kritis`, `penulis-akademik`, `cari-referensi` |
| `scripts/` | `cek_pdf.py`, `terapkan_edit.py`, `stabilo_kutipan.py` |

## Pasang

```
git clone https://github.com/Afiq222/astronot-nulis "$HOME/.claude/skills/astronot-nulis"
pip install pymupdf
```

Opsional tapi disarankan: salin isi `agents/` ke `<folder-proyek>/.claude/agents/`, lalu isi bagian bertanda `<!-- Sesuaikan: ... -->`. Buka Claude Code di folder proyek dan ketik `/astronot-nulis`.

Semua skrip punya uji diri: jalankan tanpa argumen (`python scripts/cek_pdf.py`), atau `python scripts/stabilo_kutipan.py --uji`.

## Batasan

- Claude nggak bisa login ke portal kampus atau nembus situs yang memblokir unduhan otomatis; PDF rujukan kamu siapin sendiri.
- Contoh kalimat dari Claude itu bahan. Tulis ulang pakai gayamu, dan baca sendiri sumber yang kamu kutip.

## 🌍 Pakai di luar Claude Code

Format skill ini (`SKILL.md` + `references/` + `scripts/`) adalah format **Agent Skills**, jadi nggak cuma jalan di Claude Code.

### claude.ai dan aplikasi Claude Desktop

1. Unduh repo ini: tombol **Code → Download ZIP**, atau zip folder hasil `git clone`. Pastikan di dalam zip ada satu folder yang berisi `SKILL.md`.
2. Buka **Settings → Capabilities → Skills** (nama menunya bisa sedikit beda tergantung versi aplikasi), aktifkan eksekusi kode kalau diminta, lalu **unggah zip-nya**.
3. Di percakapan baru, unggah berkas yang dibutuhkan, lalu ngobrol kayak biasa.

⚠️ Alur kerja, gaya tulisan, dan telaah jalan. Tapi subagen (`agents/`) nggak dipakai, jadi telaah "pemeriksa kutipan" dan "pembimbing kritis" dikerjakan berurutan dalam satu percakapan. Naskah juga nggak dibangun dari folder laptopmu; unggah versi terbarunya tiap sesi dan simpan sendiri tiap versi baru.

### ChatGPT, Gemini, dan asisten AI lain

Mereka nggak membaca `SKILL.md` secara otomatis, tapi isinya tetap bisa dipakai:

1. Bikin asisten khusus (Custom GPT di ChatGPT, Gem di Gemini, atau fitur serupa).
2. Tempel isi `SKILL.md` (tanpa bagian `---` di paling atas) ke kolom instruksi.
3. Unggah berkas di folder `references/` sebagai berkas pengetahuan.

⚠️ Paling cocok sebagai panduan gaya tulisan dan alur telaah. Unggah juga isi `agents/pembimbing-kritis.md` dan `agents/pemeriksa-kutipan.md` sebagai berkas pengetahuan biar asistennya tahu cara menelaah.

### Alat coding lain

Beberapa alat coding berbasis AI selain Claude Code sudah mulai mendukung format `SKILL.md` yang sama. Cek dokumentasi alatmu soal letak folder skill-nya, lalu salin folder ini ke sana.

---

## 🚀 Seri astronot

Semua skill ada di satu tempat: [**github.com/Afiq222/astronot**](https://github.com/Afiq222/astronot).

| Skill | Buat apa |
|---|---|
| [astronot-nulis](https://github.com/Afiq222/astronot-nulis) | Nulis dan revisi naskah per versi, ditelaah dua "penelaah" |
| [astronot-cekkutipan](https://github.com/Afiq222/astronot-cekkutipan) | Cek kutipan terhadap PDF sumber, stabilo buktinya |
| [astronot-nyaripaper](https://github.com/Afiq222/astronot-nyaripaper) | Nyari dan nyatet pencarian literatur secara sistematis |
| [astronot-bacapaper](https://github.com/Afiq222/astronot-bacapaper) | Catatan baca satu paper dengan nomor halaman |
| [astronot-bandingin](https://github.com/Afiq222/astronot-bandingin) | Tabel pembanding paper dan paragraf kebaruan yang aman |
| [astronot-padatkan](https://github.com/Afiq222/astronot-padatkan) | Mangkas naskah yang kelebihan halaman tanpa ngubah isi |
| [astronot-humanizer-id](https://github.com/Afiq222/astronot-humanizer-id) | Tulis ulang paragraf yang kerasa AI jadi natural |
| [astronot-protokol](https://github.com/Afiq222/astronot-protokol) | Protokol eksperimen: pembekuan aturan dan penandaan butir |
| [astronot-latiansidang](https://github.com/Afiq222/astronot-latiansidang) | Latian sidang bareng Claude sebagai dosen penguji |
| [astronot-beresinfolder](https://github.com/Afiq222/astronot-beresinfolder) | Beresin folder TA tanpa ngehapus apa pun |

## Lisensi

MIT. Bebas dipakai, diubah, dan dibagikan; lihat berkas `LICENSE`.
