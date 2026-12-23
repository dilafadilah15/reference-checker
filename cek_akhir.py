import sys
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

doc = pymupdf.open("contoh.pdf")
teks = ""
for halaman in doc:
    teks += halaman.get_text()

for kata in ["pustaka", "rujukan", "referen", "daftar"]:
    print(kata, "->", teks.lower().count(kata), "kali")

print("---- 2000 karakter terakhir ----")
print(teks[-2000:])