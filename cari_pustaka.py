import sys
import re
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

doc = pymupdf.open("contoh.pdf")
teks = ""
for halaman in doc:
    teks += halaman.get_text()

pola = re.compile(r"(daftar\s+pustaka|daftar\s+rujukan|referensi|references)", re.IGNORECASE)
cocok = list(pola.finditer(teks))
print("Kata kunci ditemukan:", len(cocok), "kali")

if cocok:
    awal = cocok[-1].end()
    pustaka = teks[awal:]
    print("Jumlah karakter daftar pustaka:", len(pustaka))
    print("---- 1000 karakter pertama ----")
    print(pustaka[:1000])
else:
    print("Daftar pustaka tidak ditemukan")