import sys
import re
from collections import Counter
import pymupdf


def baca_teks(path):
    doc = pymupdf.open(path)
    return "".join(h.get_text() for h in doc)


def bersihkan_header(teks):
    baris = [b.strip() for b in teks.splitlines()]
    hitung = Counter(b for b in baris if b)
    hasil = []
    for b in baris:
        if not b:
            continue
        if hitung[b] >= 2 and len(b) > 15:
            continue
        if b.isdigit() and len(b) <= 3:
            continue
        hasil.append(b)
    return "\n".join(hasil)


def ambil_referensi(path):
    teks = bersihkan_header(baca_teks(path))
    pola = re.compile(r"(daftar\s+pustaka|daftar\s+rujukan|referensi|references)", re.IGNORECASE)
    cocok = list(pola.finditer(teks))
    if not cocok:
        return []
    pustaka = teks[cocok[-1].end():]
    potongan = re.split(r"\[\d+\]", pustaka)
    return [" ".join(p.split()) for p in potongan if p.strip()]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    refs = ambil_referensi("contoh.pdf")
    print("Jumlah referensi:", len(refs))
    print()
    print("Referensi nomor 11:")
    print(refs[10])