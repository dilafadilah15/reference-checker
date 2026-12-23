# Reference Checker

Pengembangan Sistem Cerdas untuk Mendeteksi Halusinasi pada Referensi Akademik melalui Verifikasi Metadata Publikasi.

Sistem ini membantu dosen memeriksa daftar pustaka pada dokumen mahasiswa. Dosen mengunggah file PDF, lalu sistem mengambil daftar pustaka, memeriksa tiap referensi ke Crossref (dan OpenAlex sebagai pelengkap), dan memberi status: **Valid**, **Tidak ditemukan**, atau **Data tidak sesuai**.

## Fitur
- [x] Membaca teks dari file PDF
- [x] Mengambil bagian daftar pustaka dan memisahkannya per referensi
- [ ] Memisahkan judul, penulis, tahun, dan DOI (LLM few-shot prompting)
- [ ] Verifikasi metadata ke Crossref dan OpenAlex
- [ ] Penentuan status dengan cosine similarity (TF-IDF)
- [ ] Antarmuka web dengan Streamlit
- [ ] Penyimpanan riwayat dengan SQLite

## Arsitektur
![Arsitektur sistem](arsitektur.png)

## Teknologi
Python, PyMuPDF, Streamlit, Requests, scikit-learn, Crossref API, OpenAlex API, SQLite

## Struktur folder
```
ReferenceChecker/
├── baca_pdf.py            # membaca teks PDF
├── cari_pustaka.py        # mencari bagian daftar pustaka
├── pisah_referensi.py     # memisahkan referensi
├── ekstrak_referensi.py   # gabungan: baca, bersihkan, pisahkan
└── requirements.txt
```

## Cara menjalankan
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python ekstrak_referensi.py
```
Letakkan file PDF bernama `contoh.pdf` di folder yang sama.

## Status
Progress 2: modul pembacaan PDF dan ekstraksi daftar pustaka selesai.
Tahap berikutnya: parsing referensi dengan LLM dan verifikasi ke Crossref.

