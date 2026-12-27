#!/usr/bin/env python3
"""Membuat halaman detail paket/*.html dan rental/*.html.

Ubah isi di PAKET atau MOBIL, lalu jalankan dari folder utama:
    python3 tools/buat-halaman.py
Header dan footer diambil dari index.html, jadi jalankan lagi bila bagian itu berubah.
"""
import html, os, re

SITE = "https://ptpunyapeluangstudio-arch.github.io/dragon-trans-wisata/"
e = html.escape

TOBA = ("danau-toba", "Danau Toba", "Danau vulkanik luas yang dikelilingi perbukitan hijau, dengan banyak titik pandang.")
SAMOSIR = ("samosir", "Pulau Samosir", "Rumah adat, tarian dan peninggalan budaya Batak di tengah Danau Toba.")
SIPISO = ("sipiso-piso", "Air Terjun Sipiso-piso", "Air terjun tinggi di Tongging, dekat ujung utara Danau Toba.")
LAWANG = ("bukit-lawang", "Bukit Lawang", "Gerbang Taman Nasional Gunung Leuser, habitat orangutan Sumatera.")
MAIMUN = ("istana-maimun", "Istana Maimun", "Istana peninggalan Kesultanan Deli di pusat Kota Medan.")
MASJID = ("masjid-raya", "Masjid Raya Al-Mashun", "Masjid bersejarah dengan arsitektur khas, dekat Istana Maimun.")
TJONG = ("tjong-a-fie", "Tjong A Fie Mansion", "Rumah saudagar Tionghoa di kawasan kota lama Kesawan.")

PAKET = [
 dict(u="danau-toba", t="Danau Toba & Sumatera Utara", img="danau-toba", chips=["Lama perjalanan fleksibel", "Berangkat dari Medan", "Bisa private"],
  lead="Nikmati Danau Toba, Pulau Samosir dan alam pegunungan Karo dalam satu perjalanan dari Medan.",
  isi="Rute ini cocok untuk Anda yang baru pertama kali ke Sumatera Utara. Pemandangan danau, air terjun dan budaya Batak bisa dinikmati dalam satu perjalanan darat, dengan ritme yang disesuaikan untuk rombongan Anda.",
  stops=[TOBA, SAMOSIR, SIPISO, LAWANG],
  days=[("Hari 1", "Medan, Berastagi, Sipiso-piso, Parapat", "Berangkat dari Medan atau Bandara Kualanamu, melewati dataran tinggi Karo, lalu bermalam di sekitar Danau Toba."),
        ("Hari 2", "Pulau Samosir", "Menyeberang ke Tomok, lalu mengunjungi kampung adat dan menyaksikan budaya Batak."),
        ("Hari 3", "Parapat, Medan", "Menikmati pagi di tepi danau sebelum kembali ke Medan atau bandara.")]),
 dict(u="medan", t="Medan & sekitarnya", img="masjid-raya", chips=["Mulai setengah hari", "Wisata kota & sejarah", "Jemput hotel atau bandara"],
  lead="Jelajahi istana, masjid bersejarah dan kota lama Medan, ditutup dengan kulinernya.",
  isi="Pilihan pas bila waktu Anda terbatas, misalnya di sela perjalanan bisnis atau sebelum jadwal penerbangan. Rute bisa diperpanjang ke Berastagi bila Anda ingin udara sejuk pegunungan.",
  stops=[MAIMUN, MASJID, TJONG],
  days=[("Pagi", "Istana Maimun dan Masjid Raya", "Dua ikon Medan yang lokasinya berdekatan."),
        ("Siang", "Kesawan dan Tjong A Fie Mansion", "Menyusuri bangunan kota lama, dilanjutkan makan siang."),
        ("Sore", "Kuliner dan oleh-oleh", "Mampir ke tempat pilihan Anda sebelum diantar ke hotel atau bandara.")]),
 dict(u="luar-negeri", t="Tour luar negeri", img="singapura", chips=["Tujuan sesuai permintaan", "Keluarga atau rombongan", "Itinerary custom"],
  lead="Rencanakan perjalanan wisata internasional bersama tim yang siap membantu dari Medan.",
  isi="Beri tahu kami negara tujuan, tanggal dan jumlah peserta. Kami bantu menyusun rencana perjalanan yang sesuai dengan minat dan anggaran Anda.",
  stops=[], days=[],
  ticks=("Siapkan sebelum konsultasi", ["Negara atau kota tujuan", "Perkiraan tanggal berangkat", "Jumlah peserta dan usia anak", "Masa berlaku paspor", "Kisaran anggaran", "Tempat yang wajib dikunjungi"])),
 dict(u="domestik", t="Wisata domestik", img="gili-sekotong", chips=["Berbagai daerah di Indonesia", "Keluarga atau rombongan", "Itinerary custom"],
  lead="Liburan ke berbagai destinasi Indonesia, dirancang sesuai waktu dan minat Anda.",
  isi="Ingin pantai, pegunungan atau wisata budaya? Sampaikan suasana liburan yang Anda cari, dan kami bantu pilihkan tujuan serta susunan perjalanannya.",
  stops=[], days=[],
  ticks=("Siapkan sebelum konsultasi", ["Daerah tujuan atau suasana yang dicari", "Perkiraan tanggal dan lama liburan", "Kota keberangkatan", "Jumlah peserta dan usia anak", "Kisaran anggaran", "Pilihan hotel yang diinginkan"])),
 dict(u="keluarga-rombongan", t="Keluarga & rombongan", img="samosir", chips=["Semua usia", "Ritme santai", "Kendaraan sesuai jumlah peserta"],
  lead="Perjalanan bersama yang nyaman untuk anak, orang tua dan rombongan besar.",
  isi="Jadwal dibuat tidak terburu-buru, dengan waktu istirahat yang cukup. Kendaraan dan rute dipilih berdasarkan jumlah peserta serta kebutuhan khusus, seperti lansia atau balita.",
  stops=[TOBA, SAMOSIR, SIPISO, MAIMUN],
  days=[("Hari 1", "Medan, Berastagi, Danau Toba", "Perjalanan santai dengan beberapa titik istirahat dan foto."),
        ("Hari 2", "Pulau Samosir", "Acara bersama keluarga, wisata budaya dan waktu bebas di tepi danau."),
        ("Hari 3", "Kembali ke Medan", "Singgah untuk oleh-oleh, lalu diantar ke tujuan akhir.")]),
 dict(u="corporate-trip", t="Corporate trip", img="toba-caldera", chips=["Outing & gathering", "Perjalanan bisnis", "Transportasi rombongan"],
  lead="Outing, gathering dan perjalanan dinas perusahaan dengan satu kontak untuk transportasi dan wisata.",
  isi="Kami bantu menyesuaikan kendaraan, rute dan jadwal dengan agenda perusahaan. Cocok untuk outing tim, kunjungan tamu bisnis maupun perjalanan apresiasi karyawan.",
  stops=[TOBA, SAMOSIR], days=[],
  ticks=("Yang perlu kami ketahui", ["Tujuan acara", "Tanggal dan lama kegiatan", "Jumlah peserta", "Titik penjemputan", "Kebutuhan ruang rapat atau acara", "Kebutuhan dokumen penagihan"])),
 dict(u="private-open-trip", t="Private & open trip", img="sipiso-piso", chips=["Private trip", "Open trip", "Jadwal dikonfirmasi admin"],
  lead="Berangkat hanya dengan orang terdekat, atau bergabung bersama peserta lain.",
  isi="Dua cara menikmati perjalanan yang sama. Pilih berdasarkan jumlah peserta, keleluasaan jadwal dan anggaran Anda.",
  opt=[("Private trip", "Khusus rombongan Anda. Tanggal, rute dan waktu singgah lebih leluasa diatur."), ("Open trip", "Bergabung dengan peserta lain pada jadwal yang tersedia. Cocok bila Anda berangkat sendiri atau berdua.")],
  stops=[TOBA, SIPISO, SAMOSIR, LAWANG], days=[]),
]

MOBIL = [
 dict(u="toyota-avanza", n="Toyota Avanza", chips=["7 kursi", "MPV"], lead="MPV serbaguna untuk keluarga kecil, perjalanan dalam kota maupun luar kota.",
  cocok=["Keluarga kecil", "Antar-jemput bandara", "Perjalanan dalam kota", "Wisata ke Berastagi dan Danau Toba"]),
 dict(u="toyota-innova", n="Toyota Innova", chips=["7 kursi", "MPV premium"], lead="Kabin lebih lega untuk perjalanan jauh, tamu bisnis dan wisata keluarga.",
  cocok=["Perjalanan luar kota", "Tamu perusahaan", "Wisata keluarga", "Antar-jemput bandara dengan bagasi"]),
 dict(u="toyota-calya", n="Toyota Calya", chips=["7 kursi", "MPV"], lead="MPV ringkas tujuh kursi yang praktis untuk kebutuhan harian.",
  cocok=["Kebutuhan harian", "Keluarga kecil", "Perjalanan dalam kota", "Sewa mingguan atau bulanan"]),
 dict(u="honda-brio", n="Honda Brio", chips=["5 kursi", "Hatchback"], lead="Mobil kecil yang lincah dan mudah diparkir untuk mobilitas di Kota Medan.",
  cocok=["Mobilitas dalam kota", "Perjalanan sendiri atau berdua", "Urusan bisnis", "Sewa harian"]),
]

src = open("index.html", encoding="utf-8").read()
def rel(s):
    s = re.sub(r'href="#(top)"', 'href="../"', s)
    s = re.sub(r'href="#', 'href="../#', s)
    return s.replace('src="img/', 'src="../img/')
HEAD = rel(src[src.index('<div class="topbar">'):src.index('</header>') + 9]).replace('href="../#pesan"', 'href="#ask"')
FOOT = rel(src[src.index('<footer class="band">'):src.index('<script src="js/site.js">')])
FONT = re.search(r'<link rel="preconnect".*?rel="stylesheet">', src, re.S)[0]

def page(folder, u, title, desc, img, body):
    url = f"{SITE}{folder}/{u}.html"
    out = f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Dragon Trans Wisata Medan</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)} | Dragon Trans Wisata Medan">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{img}">
<link rel="icon" href="../img/logo-mark.svg" type="image/svg+xml">
{FONT}
<link rel="stylesheet" href="../css/style.css">
</head>
<body>

{HEAD}

<main>
{body}
</main>

{FOOT}<script src="../js/site.js"></script>
<script src="../js/detail.js"></script>
</body>
</html>
'''
    os.makedirs(folder, exist_ok=True)
    open(f"{folder}/{u}.html", "w", encoding="utf-8").write(out)

def crumb(a, anchor, t):
    return f'<nav class="crumb" aria-label="Breadcrumb"><a href="../">Beranda</a><span>/</span><a href="../#{anchor}">{a}</a><span>/</span><span aria-current="page">{e(t)}</span></nav>'

def form(k, judul, subject, fields, tombol):
    return f'''<aside><form class="book" id="ask" data-k="{k}" data-subject="{e(subject)}">
    <h2>{judul}</h2>
    <p class="note" style="margin:0">Pesan Anda terbuka di WhatsApp untuk dikirim ke admin.</p>
    <label>Nama<input id="a-name" required autocomplete="name" placeholder="Nama lengkap"></label>
    {fields}
    <button class="btn" type="submit">{tombol}</button>
    <div class="msg" id="a-msg" role="status"></div>
  </form></aside>'''

def ticks(items, cls="ticks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

for n, p in enumerate(PAKET):
    s = [f'<section><h2>Tentang perjalanan ini</h2><p>{e(p["isi"])}</p></section>']
    if p.get("opt"):
        s.append('<section><h2>Pilih cara Anda berangkat</h2><div class="opt">' + "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in p["opt"]) + "</div></section>")
    if p["stops"]:
        s.append('<section><h2>Tempat yang bisa dikunjungi</h2><div class="stops">' + "".join(f'<article class="stop"><img src="../img/{i}.jpg" alt="{e(a)}" loading="lazy"><div><h3>{e(a)}</h3><p>{e(b)}</p></div></article>' for i, a, b in p["stops"]) + "</div></section>")
    if p["days"]:
        s.append('<section><h2>Contoh itinerary</h2><p>Gambaran rute saja. Urutan, lama perjalanan dan tempat singgah disesuaikan dengan permintaan Anda.</p><ol class="days">' + "".join(f"<li><b>{e(a)}</b><h3>{e(b)}</h3><p>{e(c)}</p></li>" for a, b, c in p["days"]) + "</ol></section>")
    if p.get("ticks"):
        s.append(f'<section><h2>{e(p["ticks"][0])}</h2>{ticks(p["ticks"][1])}</section>')
    s.append("<section><h2>Tanyakan sebelum memesan</h2><p>Isi paket berbeda untuk setiap permintaan. Sebelum memesan, konfirmasikan kepada admin apa saja yang sudah termasuk.</p>" + ticks(["Kendaraan dan sopir", "Penginapan", "Tiket masuk dan penyeberangan", "Makan", "Pemandu wisata", "Cara pembayaran dan pembatalan"], "ticks ask") + "</section>")
    more = [PAKET[(n + i) % len(PAKET)] for i in (1, 2, 3)]
    fields = '''<div class="row"><label>Tanggal mulai<input type="date" data-l="Tanggal mulai"></label><label>Jumlah orang<input type="number" min="1" value="2" data-l="Jumlah orang"></label></div>
    <label>Lama perjalanan<select data-l="Lama"><option>Belum tahu</option><option>1 hari</option><option>2 hari</option><option>3 hari</option><option>4 hari</option><option>5+ hari</option></select></label>
    <label>Catatan<textarea rows="3" data-l="Catatan" placeholder="Tujuan, titik jemput atau permintaan khusus"></textarea></label>'''
    page("paket", p["u"], "Paket " + p["t"] if not p["t"].startswith("Tour") else p["t"], p["lead"], f'img/{p["img"]}.jpg', f'''<section class="dhero"><img class="photo" src="../img/{p["img"]}.jpg" alt="" fetchpriority="high"><div class="wrap">
  {crumb("Paket tour", "paket", p["t"])}
  <h1>{e(p["t"])}</h1><p class="lead">{e(p["lead"])}</p>
  <div class="chips">{"".join(f"<span>{e(c)}</span>" for c in p["chips"])}</div>
</div></section>
<div class="band"><div class="wrap detail">
  <div>{"".join(s)}</div>
  {form("tour", "Minta penawaran", "Saya mau tanya paket: " + p["t"], fields, "Kirim lewat WhatsApp")}
</div></div>
<section class="band deals-band"><div class="wrap"><div class="head"><h2>Paket lainnya</h2></div><div class="more">{"".join(f'<a class="deal" href="{m["u"]}.html"><img class="photo" src="../img/{m["img"]}.jpg" alt="" loading="lazy"><div class="ov"></div><div class="in"><h3>{e(m["t"])}</h3><div class="meta">{e(m["lead"])}</div></div></a>' for m in more)}</div></div></section>''')

for m in MOBIL:
    pic = m["u"].split("-")[1]
    fields = '''<label>Layanan<select data-l="Layanan"><option>Dengan sopir</option><option>Lepas kunci</option><option>Antar-jemput bandara / hotel</option></select></label>
    <div class="row"><label>Tanggal mulai<input type="date" data-l="Tanggal mulai"></label><label>Lama sewa<select data-l="Lama sewa"><option>1 hari</option><option>2 hari</option><option>3 hari</option><option>4-6 hari</option><option>Mingguan</option><option>Bulanan</option></select></label></div>
    <label>Lokasi jemput / antar<input data-l="Lokasi" placeholder="Contoh: Bandara Kualanamu"></label>
    <label>Tujuan<input data-l="Tujuan" placeholder="Contoh: Medan kota, Berastagi"></label>'''
    others = [x for x in MOBIL if x is not m]
    page("rental", m["u"], "Sewa " + m["n"] + " di Medan", m["lead"] + " Tersedia dengan sopir atau lepas kunci di Medan.", f"img/unit/{pic}.jpg", f'''<section class="carhero"><div class="wrap">
  {crumb("Rental mobil", "sewa", m["n"])}
  <div class="in"><div class="pic"><img src="../img/unit/{pic}.jpg" width="800" height="500" alt="{e(m["n"])}" fetchpriority="high"></div>
  <div><p class="kick">Rental mobil Medan</p><h1>{e(m["n"])}</h1><p class="lead">{e(m["lead"])}</p>
  <div class="chips">{"".join(f"<span>{e(c)}</span>" for c in m["chips"] + ["Dengan sopir", "Lepas kunci"])}</div>
  <div class="cta"><a class="btn green" data-wa="rental" data-msg="saya mau sewa {e(m["n"])}. Mohon info harga dan ketersediaannya." target="_blank" rel="noopener">Tanya harga di WhatsApp</a></div>
  <p class="note" style="margin:16px 0 0">Foto unit sebagai contoh. Ketersediaan dan harga dikonfirmasi admin.</p></div></div>
</div></section>
<div class="band"><div class="wrap detail">
  <div><section><h2>Cocok untuk</h2>{ticks(m["cocok"])}</section>
  <section><h2>Pilihan layanan</h2><div class="opt"><div><h3>Dengan sopir</h3><p>Duduk santai selama perjalanan. Cocok untuk luar kota, tamu bisnis dan rombongan keluarga.</p></div><div><h3>Lepas kunci</h3><p>Setir sendiri dan atur waktu lebih bebas. Berlaku sesuai ketentuan, persyaratannya dijelaskan admin.</p></div></div></section>
  <section><h2>Lama sewa</h2><p>Tersedia harian, mingguan dan bulanan, untuk kebutuhan pribadi maupun bisnis.</p></section>
  <section><h2>Tanyakan sebelum memesan</h2><p>Supaya biaya jelas sejak awal, konfirmasikan hal berikut kepada admin.</p>{ticks(["Harga sesuai tujuan dan lama sewa", "BBM, tol dan parkir", "Batas jam pemakaian", "Biaya antar-jemput unit", "Syarat dan jaminan lepas kunci", "Cara pembayaran dan pembatalan"], "ticks ask")}</section></div>
  {form("rental", "Cek ketersediaan", "Saya mau sewa: " + m["n"], fields, "Kirim lewat WhatsApp")}
</div></div>
<section class="band deals-band"><div class="wrap"><div class="head"><h2>Mobil lainnya</h2></div><div class="more">{"".join(f'<a class="car" href="{x["u"]}.html"><div class="pic"><img class="photo" src="../img/unit/{x["u"].split("-")[1]}.jpg" alt="" loading="lazy"></div><div class="in"><h3>{e(x["n"])}</h3><div class="spec">{"".join(f"<span>{e(c)}</span>" for c in x["chips"])}</div></div></a>' for x in others)}</div></div></section>''')
print(len(PAKET), "halaman paket,", len(MOBIL), "halaman rental")
