import sys
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

doc = pymupdf.open("contoh.pdf")
print("Jumlah halaman:", len(doc))

teks = ""
for halaman in doc:
    teks += halaman.get_text()

print("Jumlah karakter:", len(teks))
print("---- 500 karakter pertama ----")
print(teks[:500])