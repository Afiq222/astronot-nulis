# Stabilo potongan kalimat sumber yang dikutip naskah, pada SALINAN PDF (PDF asli tidak diubah).
#   python stabilo_kutipan.py <rencana.json> <folder-keluaran>
#   python stabilo_kutipan.py --uji
# rencana.json = daftar objek:
#   {"pdf": "...pdf", "halaman": 6, "potongan": "teks persis dari PDF", "status": "cocok|sebagian|tidak_cocok|halaman_salah", "catatan": "[n] klaim naskah ...; alasan"}
# "halaman" = halaman PDF (mulai 1), boleh kosong. Jalankan TANPA `python -I` (pymupdf diblokir Application Control bila -I).
import json, os, sys, tempfile
import fitz

WARNA = {"cocok": (0.2, 0.85, 0.2), "sebagian": (1, 0.85, 0), "halaman_salah": (1, 0.55, 0), "tidak_cocok": (1, 0.3, 0.3)}
LEGENDA = ("Stabilo pemeriksaan kutipan. HIJAU = sumber mendukung kalimat naskah. KUNING = hanya sebagian / naskah melebihkan. "
           "ORANYE = isinya ada tetapi di halaman lain dari yang dikutip. MERAH = sumber bertentangan dengan naskah. "
           "Arahkan kursor ke stabilo untuk membaca catatannya.")

def cari(doc, halaman, teks):
    """Kembalikan (nomor_halaman, kotak, utuh?) untuk kecocokan pertama; halaman yang disebut dicari lebih dulu."""
    urut = ([halaman - 1] if halaman else []) + [i for i in range(doc.page_count) if i != (halaman or 0) - 1]
    kata = teks.split()
    calon = [(teks, True)] + ([(" ".join(kata[:8]), False), (" ".join(kata[-8:]), False)] if len(kata) > 10 else [])
    for potong, utuh in calon:
        for i in urut:
            q = doc[i].search_for(potong, quads=True, flags=fitz.TEXT_DEHYPHENATE | fitz.TEXT_PRESERVE_WHITESPACE)
            if q: return i + 1, q, utuh
    return None, [], False

def jalankan(rencana, keluar):
    os.makedirs(keluar, exist_ok=True)
    hasil, dok = [], {}
    for r in rencana:
        if r["pdf"] not in dok:
            dok[r["pdf"]] = fitz.open(r["pdf"])
            p0 = dok[r["pdf"]][0]
            p0.add_text_annot((20, 20), LEGENDA).set_info(title="Legenda")
        d = dok[r["pdf"]]
        hal, kotak, utuh = cari(d, r.get("halaman"), " ".join(r["potongan"].split()))
        if kotak:
            pg = d[hal - 1]  # simpan halaman di variabel: anotasi hanya hidup selama objek halamannya hidup
            a = pg.add_highlight_annot(kotak)
            a.set_colors(stroke=WARNA.get(r.get("status"), WARNA["sebagian"]))
            a.set_info(title="Cek kutipan", content=r.get("catatan", ""))
            a.update()
        hasil.append({**r, "ditemukan_di_halaman": hal, "potongan_utuh_ditemukan": bool(kotak) and utuh})
    for path, d in dok.items():
        d.save(os.path.join(keluar, os.path.splitext(os.path.basename(path))[0] + "_CEK.pdf"), garbage=3, deflate=True)
    json.dump(hasil, open(os.path.join(keluar, "hasil_stabilo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for h in hasil:
        st = "TIDAK DITEMUKAN" if not h["ditemukan_di_halaman"] else f"hal {h['ditemukan_di_halaman']}" + ("" if h["potongan_utuh_ditemukan"] else " (sebagian kalimat)")
        print(f"{st:28s} {os.path.basename(h['pdf'])[:40]:40s} {h['potongan'][:60]}")
    return hasil

def uji():
    t = tempfile.mkdtemp()
    src = os.path.join(t, "contoh.pdf")
    d = fitz.open()
    for teks in ["Halaman satu tanpa isi penting.", "The agent forgot the password it had already found in the log."]:
        d.new_page().insert_text((72, 100), teks)
    d.save(src)
    h = jalankan([{"pdf": src, "halaman": 1, "potongan": "forgot the password it had already found", "status": "halaman_salah", "catatan": "uji"},
                  {"pdf": src, "halaman": 2, "potongan": "kalimat yang tidak ada di PDF", "status": "cocok", "catatan": "uji"}], os.path.join(t, "out"))
    assert h[0]["ditemukan_di_halaman"] == 2 and h[0]["potongan_utuh_ditemukan"], h[0]
    assert h[1]["ditemukan_di_halaman"] is None, h[1]
    hasil = fitz.open(os.path.join(t, "out", "contoh_CEK.pdf"))
    assert len(list(hasil[1].annots())) == 1 and len(list(hasil[0].annots())) == 1  # 1 stabilo + 1 legenda
    print("uji lulus")

if __name__ == "__main__":
    if sys.argv[1:] == ["--uji"]: uji()
    else: jalankan(json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2])
