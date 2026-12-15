"""Cek PDF naskah setelah dibangun: jumlah halaman, perkiraan jumlah rujukan, string wajib/dilarang.

Pakai (butuh pymupdf: pip install pymupdf):
  python cek_pdf.py naskah.pdf --maks 50 --wajib "kalimat baru" --dilarang "kalimat lama"
Opsi --judul-pustaka mengatur judul bagian daftar pustaka (bawaan "DAFTAR PUSTAKA").
Penanda mentah yang sering tertinggal (==, [[, ]]) selalu dicek. Keluar dengan kode 1 bila gagal.
"""
import argparse, re, sys


def periksa(teks, halaman, wajib, dilarang, maks_halaman=None):
    gagal = []
    if maks_halaman and halaman > maks_halaman:
        gagal.append(f'halaman {halaman} > {maks_halaman}')
    for s in ['==', '[[', ']]'] + list(dilarang):
        if s in teks:
            gagal.append(f'dilarang ada: {s!r} ({teks.count(s)}x)')
    for s in wajib:
        if s not in teks:
            gagal.append(f'wajib ada: {s!r}')
    return gagal


def jumlah_rujukan(teks, judul='DAFTAR PUSTAKA'):
    i = teks.rfind(judul)
    bagian = teks[i:] if i >= 0 else teks
    nomor = {int(n) for n in re.findall(r'^\[(\d+)\]', bagian, re.M)}
    return max(nomor) if nomor else 0


def main():
    import fitz  # pymupdf
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('--wajib', nargs='*', default=[])
    ap.add_argument('--dilarang', nargs='*', default=[])
    ap.add_argument('--maks', type=int)
    ap.add_argument('--judul-pustaka', default='DAFTAR PUSTAKA')
    a = ap.parse_args()
    d = fitz.open(a.pdf)
    teks = '\n'.join(p.get_text() for p in d)
    print('halaman', len(d), '| rujukan bernomor', jumlah_rujukan(teks, a.judul_pustaka))
    gagal = periksa(teks, len(d), a.wajib, a.dilarang, a.maks)
    for g in gagal:
        print('GAGAL', g)
    print('OK' if not gagal else f'{len(gagal)} masalah')
    sys.exit(1 if gagal else 0)


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        assert periksa('a 1,96² b', 50, ['1,96²'], ['1,962'], 50) == []
        assert periksa('x == y', 51, ['z'], [], 50) != []
        assert jumlah_rujukan('DAFTAR PUSTAKA\n[1] A\n[43] B') == 43
        print('uji diri ok')
    else:
        main()
