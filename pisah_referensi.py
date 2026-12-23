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
pustaka = teks[cocok[-1].end():]

potongan = re.split(r"\[\d+\]", pustaka)
referensi = [" ".join(p.split()) for p in potongan if p.strip()]

print("Jumlah referensi:", len(referensi))
print()
for i, r in enumerate(referensi, 1):
    print(i, r)
    print()