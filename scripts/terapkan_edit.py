"""Terapkan perubahan teks persis pada berkas sumber naskah (Markdown, LaTeX, JS, HTML, ...).

Setiap pasangan (teks lama, teks baru) harus muncul TEPAT SEKALI di berkasnya. Bila satu saja
gagal, tidak ada berkas yang ditulis.

Pakai:
  python terapkan_edit.py edit.json
edit.json:
  {"bab3.tex": [["teks lama persis", "teks baru"], ...], "bab1.tex": [...]}
Path berkas relatif terhadap folder tempat edit.json berada.
"""
import json, pathlib, sys


def terapkan(isi, pasangan):
    """Kembalikan (isi_baru, daftar_gagal)."""
    gagal = []
    for lama, baru in pasangan:
        n = isi.count(lama)
        if n != 1:
            gagal.append((n, lama[:70]))
            continue
        isi = isi.replace(lama, baru)
    return isi, gagal


def main(path_edit):
    p = pathlib.Path(path_edit)
    E = json.loads(p.read_text(encoding='utf-8'))
    hasil, ada_gagal = {}, False
    for nama, pasangan in E.items():
        f = p.parent / nama
        isi, gagal = terapkan(f.read_text(encoding='utf-8'), pasangan)
        for n, potong in gagal:
            print(f'GAGAL {nama}: muncul {n}x: {potong!r}')
            ada_gagal = True
        hasil[f] = isi
    if ada_gagal:
        sys.exit(1)
    for f, isi in hasil.items():
        f.write_text(isi, encoding='utf-8', newline='')
        print('ok', f.name)


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        assert terapkan('a b c', [('b', 'B')]) == ('a B c', [])
        assert terapkan('a b b', [('b', 'B')])[1] == [(2, 'b')]
        assert terapkan('a', [('x', 'y')])[1] == [(0, 'x')]
        print('uji diri ok')
    else:
        main(sys.argv[1])
