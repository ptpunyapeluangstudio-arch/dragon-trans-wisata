# Dragon Trans Wisata

Website statis PT Dragon Trans Wisata Medan: rental mobil, antar-jemput bandara, dan paket tour & wisata.

- `index.html`: seluruh halaman (HTML, CSS, JS dalam satu file)
- `img/`: foto destinasi, contoh armada (`img/unit/`), dan logo sementara (`img/logo-mark.svg`)

## Deploy
Untuk tayang, aktifkan GitHub Pages di Settings > Pages (branch `main`, folder root):
https://ptpunyapeluangstudio-arch.github.io/dragon-trans-wisata/
Setelah aktif, setiap push ke branch `main` otomatis memperbarui website.

## Mengubah isi
Semua di dalam `index.html`:
- Nomor WhatsApp: konstanta `WA` (rental dan tour), plus teks nomor di halaman
- Paket tour: array `P`
- Armada: array `V` (masih contoh)
- Destinasi: array `D`
- Warna: variabel `--blue` (navy) dan `--green` di awal CSS

Foto destinasi dari Wikimedia Commons wajib menyertakan kredit. Daftarnya ada di bagian bawah halaman; perbarui bila foto diganti.
