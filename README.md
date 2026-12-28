# Dragon Trans Wisata

Website statis PT Dragon Trans Wisata Medan: rental mobil, antar-jemput bandara, dan paket tour & wisata.
Tayang di https://ptpunyapeluangstudio-arch.github.io/dragon-trans-wisata/ (GitHub Pages, branch `main`). Setiap push otomatis memperbarui website.

## Mengubah isi
- **Semua halaman selain beranda:** ubah `tools/isi.py`, lalu jalankan `python3 tools/buat-halaman.py` (Python 3.12+). Jangan edit file di `paket/`, `rental/`, `layanan/`, `destinasi/`, `panduan/` langsung karena akan tertimpa.
- **Beranda:** `index.html`. Header, footer, contoh rute dan panduan di dalamnya diisi oleh skrip yang sama.
- **Menu, footer dan tata letak halaman:** `tools/buat-halaman.py`.
- **Nomor WhatsApp:** `WA` di `js/site.js`, plus teks nomor di `index.html`, `tools/isi.py` dan `tools/buat-halaman.py`.
- **Bahasa:** `BAHASA` di `tools/buat-halaman.py`. Terjemahan memakai Google Translate (kode di akhir `js/site.js`); nama merek dan mobil diberi kelas `notranslate`.
- **Warna:** `--blue` (navy) dan `--green` di awal `css/style.css`.

## Fitur paket
- **Pencari paket:** pertanyaan `CARI` dan kecocokan tiap paket `COCOK` di `tools/isi.py`. Paket baru wajib ditambahkan ke `COCOK`.
- **Peta rute:** `TITIK` dan `RUTE` di `tools/isi.py`. Bentuk pantai dan danau (`tools/peta.json`) dari Natural Earth, domain publik.

## Foto
Foto destinasi berasal dari Wikimedia Commons dan wajib menyertakan kredit. Datanya di `tools/foto.json` dan tampil di `kredit-foto.html`; perbarui bila foto diganti.
