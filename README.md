# Dragon Trans Wisata

Website statis PT Dragon Trans Wisata Medan: rental mobil, antar-jemput bandara, dan paket tour & wisata.

- `index.html`: beranda
- `paket/` dan `rental/`: halaman detail, dibuat oleh `tools/buat-halaman.py` (jangan diedit langsung)
- `css/style.css`, `js/site.js`, `js/detail.js`: tampilan dan fungsi bersama
- `img/`: foto destinasi, contoh armada (`img/unit/`), dan logo sementara (`img/logo-mark.svg`)

## Deploy
Untuk tayang, aktifkan GitHub Pages di Settings > Pages (branch `main`, folder root):
https://ptpunyapeluangstudio-arch.github.io/dragon-trans-wisata/
Setelah aktif, setiap push ke branch `main` otomatis memperbarui website.

## Mengubah isi
- Nomor WhatsApp: konstanta `WA` di `js/site.js`, plus teks nomor di `index.html`
- Isi halaman detail: `PAKET` dan `MOBIL` di `tools/buat-halaman.py`, lalu jalankan `python3 tools/buat-halaman.py`. Jalankan juga setelah mengubah header atau footer

Di `index.html`:
- Paket tour: array `P`
- Armada: array `V` (masih contoh)
- Destinasi: array `D`
- Warna: variabel `--blue` (navy) dan `--green` di awal `css/style.css`

Foto destinasi dari Wikimedia Commons wajib menyertakan kredit. Daftarnya ada di bagian bawah halaman; perbarui bila foto diganti.
