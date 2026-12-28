#!/usr/bin/env python3
"""Membuat semua halaman selain isi beranda. Isi ada di tools/isi.py.

    python3 tools/buat-halaman.py

Header, footer dan kartu panduan di index.html ikut diperbarui.
"""
import html, json, os, re, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from isi import *

e = html.escape
FOTO = json.load(open("tools/foto.json", encoding="utf-8"))
P = {p["u"]: p for p in PAKET}
D = {d["u"]: d for d in DESTINASI}
HALAMAN = []

MENU = [("index.html", "Beranda"), ("layanan.html", "Layanan"), ("paket.html", "Paket tour"), ("rental-mobil.html", "Rental mobil"), ("destinasi.html", "Destinasi"), ("tentang.html", "Tentang"), ("kontak.html", "Kontak")]
LAIN = [("galeri.html", "Galeri"), ("panduan.html", "Panduan"), ("tanya-jawab.html", "Tanya jawab")]
BAHASA = [("id", "Indonesia"), ("en", "English"), ("ms", "Bahasa Melayu"), ("zh-CN", "中文（简体）"), ("ja", "日本語"), ("nl", "Nederlands")]
INDUK = {"layanan": "layanan.html", "paket": "paket.html", "rental": "rental-mobil.html", "destinasi": "destinasi.html", "panduan": "panduan.html"}

def li(items):
    return "".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in items)

def logo():
    return '<a class="logo notranslate" translate="no" href="index.html"><img src="img/logo-mark.svg" width="58" height="44" alt=""><span><b>Dragon Trans <em>Wisata</em></b><small>TOUR &amp; RENTAL MEDAN</small></span></a>'

def header(aktif, pesan):
    a = lambda u, t, c="": f'<a href="{u}"{c}{" aria-current=page" if u == aktif else ""}>{e(t)}</a>'
    return f'''<div class="topbar" role="region" aria-label="Info singkat"><span><i data-i="plane"></i>Antar-jemput Bandara Kualanamu</span><span><i data-i="shield"></i>Melayani sejak 2016</span><span><i data-i="car"></i>Rental mobil</span><span><i data-i="map"></i>Paket tour domestik &amp; luar negeri</span></div>
<header id="hdr"><div class="wrap">
  {logo()}
  <nav id="menu" aria-label="Menu utama">{"".join(a(u, t) for u, t in MENU)}{"".join(a(u, t, ' class="mo"') for u, t in LAIN)}</nav>
  <a class="btn arr" href="{pesan}">Pesan sekarang</a>
  <div class="lang notranslate" translate="no"><i data-i="globe"></i><b id="lang-kode">ID</b><select id="lang" aria-label="Bahasa / Language">{"".join(f'<option value="{k}">{n}</option>' for k, n in BAHASA)}</select></div>
  <button class="burger" id="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</div></header>'''

WA_PATH = re.search(r'id="wa-float".*?(<path .*?/>)</svg>', open("index.html", encoding="utf-8").read(), re.S)[1]
def footer():
    return f'''<footer class="band"><div class="wrap">
  <div>{logo()}<p style="margin-top:14px">PT Dragon Trans Wisata Medan. Jasa rental mobil dan perjalanan wisata di Kota Medan, Sumatera Utara, sejak 2016.</p>
  <ul class="fc"><li><a data-wa="rental" data-msg="saya mau tanya rental mobil." target="_blank" rel="noopener">Rental mobil: 0813-2211-2806</a></li><li><a data-wa="tour" data-msg="saya mau tanya paket tour &amp; wisata." target="_blank" rel="noopener">Paket tour: 0821-6769-6575</a></li><li><a href="https://www.instagram.com/dragon_trans_wisata/" target="_blank" rel="noopener">IG @dragon_trans_wisata</a></li><li><a href="https://www.tiktok.com/@dragontranswisata" target="_blank" rel="noopener">TikTok @dragontranswisata</a></li><li>Facebook: Dragon Trans &amp; Tour</li></ul></div>
  <div><h2>Layanan</h2><ul>{li([(f"layanan/{l['u']}.html", l["t"]) for l in LAYANAN])}{li([("paket.html", "Paket tour & wisata")])}</ul></div>
  <div><h2>Destinasi</h2><ul>{li([(f"destinasi/{d['u']}.html", d["t"]) for d in DESTINASI])}</ul></div>
  <div><h2>Informasi</h2><ul>{li([("tentang.html", "Tentang kami")] + LAIN + [("syarat.html", "Syarat pemesanan"), ("privasi.html", "Kebijakan privasi"), ("kontak.html", "Kontak")])}</ul></div>
</div>
<div class="copy"><span class="notranslate" translate="no">© 2026 PT Dragon Trans Wisata Medan. Semua hak dilindungi.</span><a href="kredit-foto.html">Kredit foto</a></div>
</footer>

<div class="wapop" id="wapop" hidden><b>Chat WhatsApp</b><a data-wa="rental" data-msg="saya mau tanya rental mobil." target="_blank" rel="noopener">Rental Mobil</a><a data-wa="tour" data-msg="saya mau tanya paket tour &amp; wisata." target="_blank" rel="noopener">Paket Tour &amp; Wisata</a></div>
<button class="wa" id="wa-float" type="button" aria-label="Chat WhatsApp" aria-expanded="false" aria-controls="wapop"><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff" aria-hidden="true">{WA_PATH}</svg></button>
'''

NOMOR = dict(re.findall(r"(rental|tour):\{n:'(\d+)'", open("js/site.js", encoding="utf-8").read()))
def wa(s):
    """Isi href tombol WhatsApp supaya tetap berfungsi tanpa JavaScript."""
    # nilai pilihan form tetap berbahasa Indonesia walau halamannya diterjemahkan
    s = re.sub(r"<option((?:(?! value=)[^>])*)>([^<$]*)</option>", lambda m: f'<option{m[1]} value="{m[2]}">{m[2]}</option>', s)
    s = re.sub(r'(<a\b[^>]*?) href="https://wa\.me/[^"]*"([^>]*data-wa=)', r"\1\2", s)
    return re.sub(r'data-wa="(\w+)" data-msg="([^"]*)"(?: href="https://wa\.me/[^"]*")?', lambda m: f'{m[0].split(" href=")[0]} href="https://wa.me/{NOMOR[m[1]]}?text={quote("Halo Dragon Trans Wisata, " + html.unescape(m[2]))}"', s)

FONT = re.search(r'<link rel="preconnect".*?rel="stylesheet">', open("index.html", encoding="utf-8").read(), re.S)[0]

def page(path, title, desc, img, body, noindex=False, akar=None):
    """Tulis satu halaman. Semua tautan di body ditulis dari folder utama."""
    dalam = "/" in path
    aktif = INDUK[path.split("/")[0]] if dalam else path
    isi = f'''{header(aktif, "#ask" if 'id="ask"' in body else "kontak.html")}

<main>
{body}
</main>

{footer()}<script src="js/site.js"></script>
<script src="js/detail.js"></script>'''
    kepala = f'''<link rel="icon" href="img/logo-mark.svg" type="image/svg+xml">
{FONT}
<link rel="stylesheet" href="css/style.css">'''
    pre = akar if akar else ("../" if dalam else "")
    def rel(s):
        s = re.sub(r'(href|src)="(?!https?:|#|data:|mailto:)([^"]+)"', lambda m: f'{m[1]}="{pre}{m[2]}"', s)
        return s.replace(f'{pre}index.html"', f'{pre or "./"}"')
    robots = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{SITE}{path}">'
    out = f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Dragon Trans Wisata Medan</title>
<meta name="description" content="{e(desc)}">
{robots}
<meta property="og:title" content="{e(title)} | Dragon Trans Wisata Medan">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{img}">
{rel(kepala)}
</head>
<body>

{rel(isi)}
</body>
</html>
'''
    if dalam: os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(wa(out))
    if not noindex: HALAMAN.append(path)

# ---------- potongan ----------
def crumb(t, induk=None):
    s = '<nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Beranda</a><span>/</span>'
    if induk: s += f'<a href="{induk[0]}">{e(induk[1])}</a><span>/</span>'
    return s + f'<span aria-current="page">{e(t)}</span></nav>'

def chips(c): return f'<div class="chips">{"".join(f"<span>{e(x)}</span>" for x in c)}</div>' if c else ""

def hero(t, lead, img, c=(), induk=None, h1=None, kecil=False, bawah=""):
    return f'''<section class="dhero{" sm" if kecil else ""}"><img class="photo" src="img/{img}.jpg" alt="" fetchpriority="high"><div class="wrap">
  {crumb(t, induk)}
  <h1>{e(h1 or t)}</h1><p class="lead">{e(lead)}</p>
  {chips(c)}{bawah}
</div></section>'''

def bagikan(path, t):
    pesan = quote(f"Lihat paket {t} dari Dragon Trans Wisata: {SITE}{path}")
    return f'<div class="bagi"><a class="btn white" href="https://wa.me/?text={pesan}" target="_blank" rel="noopener">Bagikan ke WhatsApp</a><button class="btn kaca" type="button" data-salin="{SITE}{path}">Salin link</button><span role="status"><span hidden>Link tersalin</span></span></div>'

PETA = json.load(open("tools/peta.json", encoding="utf-8"))
def peta(jalur, judul, balik=True):
    """Peta skematis. jalur: daftar (kelas warna, [nama titik]). Garis pantai dan danau dari Natural Earth."""
    W, H = 600, 470
    kunci = list(dict.fromkeys(k for _, ks in jalur for k in ks))
    xs, ys = [TITIK[k][0] for k in kunci], [TITIK[k][1] for k in kunci]
    h = max((max(ys) - min(ys)) * 1.42, (max(xs) - min(xs)) * 2.15 * H / W, .8)
    cx, cy, k_ = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, H / h
    xy = lambda x, y: ((x - cx) * k_ + W / 2, H / 2 - (y - cy) * k_)
    d = lambda r: "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in (xy(*q) for q in r)) + "Z"
    def garis(a, b, lengkung, kelas):
        (x1, y1), (x2, y2) = xy(*TITIK[a][:2]), xy(*TITIK[b][:2])
        mx, my = (x1 + x2) / 2 - (y2 - y1) * lengkung, (y1 + y2) / 2 + (x2 - x1) * lengkung
        return f'<path class="{kelas}" d="M{x1:.0f} {y1:.0f}Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}"/>'
    s = ""
    for kelas, ks in jalur:
        if balik and ks[-1] != ks[0]:
            pulang = ["samosir", "parapat", "medan"] if ks[-1] == "samosir" else [ks[-1], "medan"]
            s += garis(pulang[-2], "medan", .03 if ("medan", pulang[-2]) in zip(ks, ks[1:]) else .16, "pulang")
        # rute darat ke Parapat memutar di sisi timur danau
        s += "".join(garis(a, b, -.3 if a == "sipiso" else -.2 if b == "parapat" else .1, "feri" if b == "samosir" else kelas) for a, b in zip(ks, ks[1:]))
    t = ""
    for n, k in enumerate(kunci, 1):
        x, y = xy(*TITIK[k][:2]); arah = TITIK[k][3]
        dx, dy, j = {"kanan": (19, 6, "start"), "kiri": (-19, 6, "end"), "bawah": (0, 38, "middle")}[arah]
        t += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13"/><text class="no" x="{x:.0f}" y="{y + 5:.0f}">{n}</text><text x="{x + dx:.0f}" y="{y + dy:.0f}" text-anchor="{j}">{e(TITIK[k][2])}</text>'
    lx, ly = xy(98.49, 2.75)
    danau = f'<text class="air" x="{lx:.0f}" y="{ly:.0f}">Danau Toba</text>' if ly < H - 8 else ""
    return f'<svg class="peta notranslate" translate="no" viewBox="0 0 {W} {H}" role="img" aria-label="{e(judul)}"><rect width="{W}" height="{H}" class="laut"/><path class="darat" d="{d(PETA["daratan"])}"/><path class="laut" d="{d(PETA["toba"])}"/>{s}{t}{danau}</svg>'

def gmaps(ks, kembali=True):
    n = [TITIK[k][4] + ", Sumatera Utara" for k in ks]
    if kembali: n.append(n[0])
    return "https://www.google.com/maps/dir/?api=1&amp;travelmode=driving&amp;origin=" + quote(n[0]) + "&amp;destination=" + quote(n[-1]) + (("&amp;waypoints=" + quote("|".join(n[1:-1]))) if n[1:-1] else "")

def rute(u):
    r = RUTE[u]; ks = [k for k, _ in r]
    daftar = "".join(f'<li><b class="notranslate">{e(TITIK[k][2])}</b><span>{e(x)}</span></li>' for k, x in r)
    return f'<div class="rute">{peta([("jalan", ks)], "Peta rute: " + ", ".join(TITIK[k][2] for k in ks) + ", kembali ke Medan")}<ol>{daftar}</ol></div><p class="note">Peta skematis, garisnya bukan jalur jalan sebenarnya. Garis putus-putus menunjukkan perjalanan pulang{" dan titik-titik menunjukkan penyeberangan feri" if "samosir" in ks else ""}.</p><p><a class="btn ghost" href="{gmaps(ks)}" target="_blank" rel="noopener">Buka di Google Maps</a></p>'

def ticks(items, cls="ticks"): return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"
def par(items): return "".join(f"<p>{e(i)}</p>" for i in items)
def sec(h, isi): return f"<section><h2>{e(h)}</h2>{isi}</section>"
def faq(items, buka=True): return "".join(f"<details{' open' if buka and not i else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(items))
def band(isi, soft=False): return f'<section class="band{" deals-band" if soft else ""}"><div class="wrap">{isi}</div></section>'
def head(k, h, lead="", kanan=""): return f'<div class="head"><div><p class="kick">{e(k)}</p><h2>{e(h)}</h2>{f"<p class=lead>{e(lead)}</p>" if lead else ""}</div>{kanan}</div>'

def kartu(href, img, t, x, label="", d=""):
    return f'<a class="pk" href="{href}"{d}><div class="pic"><img src="img/{img}.jpg" alt="" loading="lazy">{f"<span class=badge>{e(label)}</span>" if label else ""}</div><div class="in"><h3>{e(t)}</h3><p>{e(x)}</p><span class="go">Lihat detail</span></div></a>'
def kpaket(u): p = P[u]; return kartu(f"paket/{u}.html", p["img"], p["t"], p["lead"], p["d"], f' data-g="{p["g"]}" data-cocok="{"|".join(COCOK[u])}"')
def grid(items): return f'<div class="pks">{"".join(items)}</div>'
def tempat(keys, tanpa=None):
    s = ""
    for k in keys:
        i, a, b, d = TEMPAT[k]
        a_ = e(a) if d == tanpa else f'<a href="destinasi/{d}.html">{e(a)}</a>'
        s += f'<article class="stop"><img src="img/{i}.jpg" alt="{e(a)}" loading="lazy"><div><h3>{a_}</h3><p>{e(b)}</p></div></article>'
    return f'<div class="stops">{s}</div>'
def langkah(items): return '<ol class="steps">' + "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in items) + "</ol>"
def kmobil(m):
    return f'<article class="car"><a class="pic" href="rental/{m["u"]}.html" tabindex="-1" aria-hidden="true"><img class="photo" src="img/unit/{m["foto"]}.jpg" alt="" loading="lazy"></a><div class="in"><h3 class="notranslate">{e(m["n"])}</h3><div class="spec"><span>{m["kursi"]}</span><span>{m["tipe"]}</span></div><div class="row"><a class="btn" data-wa="rental" data-msg="saya mau sewa {e(m["n"])}. Mohon info harga dan ketersediaannya." target="_blank" rel="noopener">Tanya harga</a><a class="btn line" href="rental/{m["u"]}.html">Detail<span class="vh"> {e(m["n"])}</span></a></div></div></article>'
NOTE = '<p class="note" style="margin-top:16px">Foto unit sebagai contoh. Pilihan mobil, ketersediaan dan harga dikonfirmasi admin. Lepas kunci berlaku sesuai ketentuan.</p>'

F_TOUR = '''<div class="row"><label>Tanggal mulai<input type="date" data-l="Tanggal mulai"></label><label>Jumlah orang<input type="number" min="1" value="2" data-l="Jumlah orang"></label></div>
    <label>Lama perjalanan<select data-l="Lama"><option>Belum tahu</option><option>1 hari</option><option>2 hari</option><option>3 hari</option><option>4 hari</option><option>5+ hari</option></select></label>
    <label>Catatan<textarea rows="3" data-l="Catatan" placeholder="Tujuan, titik jemput atau permintaan khusus"></textarea></label>'''
LAMA = '<div class="row"><label>Tanggal mulai<input type="date" data-l="Tanggal mulai"></label><label>Lama sewa<select data-l="Lama sewa"><option>1 hari</option><option>2 hari</option><option>3 hari</option><option>4-6 hari</option><option>Mingguan</option><option>Bulanan</option></select></label></div>'
LOKASI = '''<label>Lokasi jemput / antar<input type="text" data-l="Lokasi" placeholder="Contoh: Bandara Kualanamu"></label>
    <label>Tujuan<input type="text" data-l="Tujuan" placeholder="Contoh: Medan kota, Berastagi"></label>'''
F_MOBIL = '<label>Layanan<select data-l="Layanan"><option>Dengan sopir</option><option>Lepas kunci</option><option>Antar-jemput bandara / hotel</option></select></label>\n    ' + LAMA + LOKASI
PILIH = f'<label>Mobil<select data-l="Mobil"><option>Sesuai saran admin</option>{"".join(f"<option>{m["n"]}</option>" for m in MOBIL)}</select></label>'
F_BANDARA = '''<label>Keperluan<select data-l="Keperluan"><option>Dijemput dari bandara</option><option>Diantar ke bandara</option><option>Antar dan jemput</option></select></label>
    <div class="row"><label>Tanggal<input type="date" data-l="Tanggal"></label><label>Jam tiba / terbang<input type="time" data-l="Jam"></label></div>
    <div class="row"><label>No. penerbangan<input type="text" data-l="No. penerbangan"></label><label>Jumlah orang<input type="number" min="1" value="2" data-l="Jumlah orang"></label></div>
    <label>Alamat jemput / tujuan<input type="text" data-l="Alamat" placeholder="Hotel, alamat rumah atau kota"></label>'''

def form(k, judul, subject, fields, bungkus=True):
    f = f'''<form class="book" id="ask"{f' data-k="{k}"' if k else ""} data-subject="{e(subject)}">
    <h2>{judul}</h2>
    <p class="note" style="margin:0">Pesan Anda terbuka di WhatsApp untuk dikirim ke admin.</p>
    <label>Nama<input type="text" id="a-name" required autocomplete="name" placeholder="Nama lengkap"></label>
    {fields}
    <button class="btn" type="submit">Kirim lewat WhatsApp</button>
    <div class="msg notranslate" id="a-msg" role="status"></div>
  </form>'''
    return f"<aside>{f}</aside>" if bungkus else f

def detail(isi, frm): return f'<div class="band"><div class="wrap detail">\n  <div>{"".join(isi)}</div>\n  {frm}\n</div></div>'
AJAK = '''<section class="band"><div class="wrap ajak"><div><h2>Belum menemukan yang cocok?</h2><p>Ceritakan tanggal, tujuan dan jumlah orang. Kami bantu susun perjalanannya.</p></div><div class="acts"><a class="btn green" data-wa="tour" data-msg="saya mau konsultasi rencana perjalanan." target="_blank" rel="noopener">Konsultasi paket tour</a><a class="btn ghost" data-wa="rental" data-msg="saya mau tanya rental mobil." target="_blank" rel="noopener">Tanya rental mobil</a></div></div></section>'''

# ---------- paket ----------
GRUP = [("semua", "Semua"), ("sumut", "Sumatera Utara"), ("kelompok", "Keluarga & grup"), ("jauh", "Domestik & luar negeri")]
page("paket.html", "Paket Tour & Wisata", "Pilihan paket wisata Danau Toba, Berastagi, Bukit Lawang, Medan, domestik dan luar negeri. Rute dapat disesuaikan.", "img/danau-toba.jpg",
 hero("Paket tour & wisata", "Mulai dari rute siap pakai atau ceritakan keinginan Anda. Semuanya dapat disesuaikan.", "danau-toba", kecil=True)
 + band('<form class="cari" id="cari" aria-label="Pencari paket"><p class="kick">Pencari paket</p><h2>Bantu saya memilih</h2><p class="lead">Jawab tiga pertanyaan singkat. Boleh dilewati bila belum yakin.</p><div class="tanya">'
   + "".join(f'<fieldset><legend>{e(q)}</legend>' + "".join(f'<label><input type="radio" name="{n}" value="{v}" data-t="{e(t)}"><span>{e(t)}</span></label>' for v, t in o) + "</fieldset>" for n, q, o in CARI)
   + '</div><div id="hasil" aria-live="polite" hidden><h3>Paket yang cocok untuk Anda</h3><div class="pks"></div><div class="acts"><a class="btn green" data-wa="tour" data-msg="saya sedang mencari paket wisata." target="_blank" rel="noopener">Tanya admin soal pilihan ini</a><button class="btn ghost" type="reset">Ulangi</button></div></div></form>', True)
 + band(f'<h2 class="vh">Daftar paket</h2><div class="tabs" id="saring" role="group" aria-label="Saring paket" style="margin-bottom:26px">{"".join(f"""<button type="button" data-g="{g}" aria-pressed="{str(g == "semua").lower()}">{e(t)}</button>""" for g, t in GRUP)}</div>' + grid([kpaket(p["u"]) for p in PAKET]) + '<p class="note" style="margin-top:20px">Lama perjalanan dan rute adalah contoh. Harga dan isi paket dikonfirmasi admin sesuai tanggal dan jumlah peserta.</p>') + AJAK)
for p in PAKET:
    s = [sec("Tentang perjalanan ini", par(p["isi"]))]
    if p.get("opt"): s.append(sec("Pilih cara Anda berangkat", '<div class="opt">' + "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in p["opt"]) + "</div>"))
    if p["stops"]: s.append(sec("Tempat yang bisa dikunjungi", tempat(p["stops"])))
    if p["days"]: s.append(sec("Contoh itinerary", '<p>Gambaran rute saja. Urutan, lama perjalanan dan tempat singgah disesuaikan dengan permintaan Anda.</p><ol class="days">' + "".join(f"<li><b>{e(a)}</b><h3>{e(b)}</h3><p>{e(c)}</p></li>" for a, b, c in p["days"]) + "</ol>"))
    if p["u"] in RUTE: s.append(sec("Peta rute", rute(p["u"])))
    if p.get("siap"): s.append(sec("Siapkan sebelum konsultasi", ticks(p["siap"])))
    s.append(sec("Tanyakan sebelum memesan", "<p>Isi paket berbeda untuk setiap permintaan. Konfirmasikan kepada admin apa saja yang sudah termasuk.</p>" + ticks(TANYA_PAKET, "ticks ask")))
    s.append(sec("Tips perjalanan", ticks(p["tips"], "ticks one")))
    s.append(sec("Pertanyaan umum", faq(FAQ[2][1][:2] + FAQ[0][1][2:4])))
    lain = [x["u"] for x in PAKET if x["g"] == p["g"] and x is not p] + [x["u"] for x in PAKET if x["g"] != p["g"]]
    page(f'paket/{p["u"]}.html', p["t"] if p["t"].startswith("Tour") else "Paket " + p["t"], p["lead"], f'img/{p["img"]}.jpg',
     hero(p["t"], p["lead"], p["img"], p["chips"], ("paket.html", "Paket tour"), bawah=bagikan(f'paket/{p["u"]}.html', p["t"])) + detail(s, form("tour", "Minta penawaran", "Saya mau tanya paket: " + p["t"], F_TOUR))
     + band(head("Pilihan lain", "Paket lainnya", kanan='<a class="btn ghost" href="paket.html">Semua paket</a>') + grid([kpaket(u) for u in lain[:3]]), True))

# ---------- rental ----------
tabel = '<div class="tblw" tabindex="0" role="region" aria-label="Perbandingan mobil"><table class="tbl"><thead><tr><th scope="col">Mobil</th><th scope="col">Kursi</th><th scope="col">Tipe</th><th scope="col">Nyaman untuk</th><th scope="col">Cocok untuk</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row"><a href="rental/{m["u"]}.html">{m["n"]}</a></th><td>{m["kursi"]}</td><td>{m["tipe"]}</td><td>{m["nyaman"]}</td><td>{e(m["cocok"][0])}, {e(m["cocok"][1][0].lower() + m["cocok"][1][1:])}</td></tr>' for m in MOBIL) + "</tbody></table></div>"
page("rental-mobil.html", "Rental Mobil Medan", "Sewa mobil di Medan dengan sopir atau lepas kunci. Harian, mingguan dan bulanan, termasuk antar-jemput bandara.", "img/unit/innova.jpg",
 hero("Rental mobil", "Dengan sopir atau lepas kunci, untuk harian, mingguan maupun bulanan.", "toba-caldera", ["Dengan sopir", "Lepas kunci", "Antar-jemput bandara"], h1="Rental mobil di Medan", kecil=True)
 + band(head("Pilihan mobil", "Pilih sesuai jumlah penumpang") + f'<div class="fleet">{"".join(kmobil(m) for m in MOBIL)}</div>' + NOTE)
 + band(head("Perbandingan", "Mobil mana yang cocok?", "Hitung juga bagasi. Untuk perjalanan jauh, sisakan ruang supaya semua duduk nyaman.") + tabel, True)
 + band(head("Jenis layanan", "Cara Anda memakai mobil") + '<div class="svcs">' + "".join(f'<a class="sv" href="layanan/{l["u"]}.html"><i data-i="{l["ico"]}"></i><h3>{e(l["t"])}</h3><p>{e(l["lead"])}</p></a>' for l in LAYANAN) + "</div>")
 + f'<section class="band deals-band"><div class="wrap two"><div><p class="kick">FAQ</p><h2>Seputar rental mobil</h2><div style="margin-top:20px">{faq(FAQ[1][1])}</div></div>{form("rental", "Cek ketersediaan", "Saya mau sewa mobil", PILIH + F_MOBIL, False)}</div></section>')
for m in MOBIL:
    page(f'rental/{m["u"]}.html', f'Sewa {m["n"]} di Medan', m["lead"] + " Tersedia dengan sopir atau lepas kunci di Medan.", f'img/unit/{m["foto"]}.jpg', f'''<section class="carhero"><div class="wrap">
  {crumb(m["n"], ("rental-mobil.html", "Rental mobil"))}
  <div class="in"><div class="pic"><img src="img/unit/{m["foto"]}.jpg" width="800" height="500" alt="{e(m["n"])}" fetchpriority="high"></div>
  <div><p class="kick">Rental mobil Medan</p><h1 class="notranslate">{e(m["n"])}</h1><p class="lead">{e(m["lead"])}</p>
  {chips([m["kursi"], m["tipe"], "Dengan sopir", "Lepas kunci"])}
  <div class="cta"><a class="btn green" data-wa="rental" data-msg="saya mau sewa {e(m["n"])}. Mohon info harga dan ketersediaannya." target="_blank" rel="noopener">Tanya harga di WhatsApp</a></div>
  <p class="note" style="margin:16px 0 0">Foto unit sebagai contoh. Ketersediaan dan harga dikonfirmasi admin.</p></div></div>
</div></section>''' + detail([
     sec("Tentang mobil ini", par([m["isi"]]) + f'<dl class="fakta"><div><dt>Kapasitas</dt><dd>{m["kursi"]}</dd></div><div><dt>Tipe</dt><dd>{m["tipe"]}</dd></div><div><dt>Nyaman untuk</dt><dd>{m["nyaman"]}</dd></div></dl>'),
     sec("Cocok untuk", ticks(m["cocok"])),
     sec("Pilihan layanan", '<div class="opt"><div><h3><a href="layanan/rental-dengan-sopir.html">Dengan sopir</a></h3><p>Duduk santai selama perjalanan. Cocok untuk luar kota, tamu bisnis dan keluarga.</p></div><div><h3><a href="layanan/rental-lepas-kunci.html">Lepas kunci</a></h3><p>Setir sendiri dan atur waktu lebih bebas. Berlaku sesuai ketentuan.</p></div></div>'),
     sec("Tanyakan sebelum memesan", "<p>Supaya biaya jelas sejak awal, konfirmasikan hal berikut kepada admin.</p>" + ticks(["Harga sesuai tujuan dan lama sewa", "BBM, tol dan parkir", "Batas jam pemakaian", "Biaya antar-jemput unit", "Syarat dan jaminan lepas kunci", "Cara pembayaran dan pembatalan"], "ticks ask")),
     sec("Pertanyaan umum", faq(FAQ[1][1]))], form("rental", "Cek ketersediaan", "Saya mau sewa: " + m["n"], F_MOBIL))
     + band(head("Pilihan lain", "Mobil lainnya", kanan='<a class="btn ghost" href="rental-mobil.html">Semua mobil</a>') + f'<div class="fleet">{"".join(kmobil(x) for x in MOBIL if x is not m)}</div>', True))

# ---------- layanan ----------
page("layanan.html", "Layanan", "Rental mobil, antar-jemput bandara, transportasi bisnis dan paket wisata dari Medan.", "img/danau-toba.jpg",
 hero("Layanan", "Transportasi dan wisata dalam satu tempat, dari kebutuhan harian sampai liburan keluarga.", "toba-senja", h1="Layanan kami", kecil=True)
 + band('<div class="rows">' + "".join(f'<article><img src="img/{l["img"]}.jpg" alt="" loading="lazy"><div><h2>{e(l["t"])}</h2><p>{e(l["isi"][0])}</p>{ticks(l["untuk"])}<a class="btn" href="layanan/{l["u"]}.html">Selengkapnya<span class="vh"> tentang {e(l["t"])}</span></a></div></article>' for l in LAYANAN)
 + f'<article><img src="img/samosir.jpg" alt="" loading="lazy"><div><h2>Paket tour &amp; wisata</h2><p>Paket Danau Toba, Medan dan sekitarnya, domestik sampai luar negeri. Tersedia untuk keluarga, perusahaan, private maupun open trip.</p>{ticks(["Danau Toba & Sumatera Utara", "Keluarga & rombongan", "Corporate trip", "Domestik & luar negeri"])}<a class="btn" href="paket.html">Lihat semua paket</a></div></article></div>') + AJAK)
for l in LAYANAN:
    f = F_BANDARA if l["u"].startswith("antar") else (PILIH + LAMA + LOKASI)
    page(f'layanan/{l["u"]}.html', l["t"] + " Medan", l["lead"], f'img/{l["img"]}.jpg' if l["img"] != "bandara" else "img/danau-toba.jpg",
     hero(l["t"], l["lead"], l["img"], induk=("layanan.html", "Layanan")) + detail([
      sec("Tentang layanan ini", par(l["isi"])), sec("Cocok untuk", ticks(l["untuk"])), sec("Cara kerjanya", langkah(l["langkah"])),
      sec("Tanyakan sebelum memesan", ticks(l["tanya"], "ticks ask")), sec("Pertanyaan umum", faq(l["faq"]))], form("rental", "Pesan layanan", "Saya mau pesan: " + l["t"], f))
     + band(head("Pilihan mobil", "Mobil yang bisa dipilih", kanan='<a class="btn ghost" href="rental-mobil.html">Bandingkan mobil</a>') + f'<div class="fleet">{"".join(kmobil(m) for m in MOBIL)}</div>' + NOTE, True))

# ---------- destinasi ----------
kdes = lambda d: kartu(f'destinasi/{d["u"]}.html', d["img"], d["t"], d["lead"], d["chips"][0])
page("destinasi.html", "Destinasi Wisata Sumatera Utara", "Danau Toba, Samosir, Berastagi, Bukit Lawang dan Kota Medan: tempat menarik, tips dan paket perjalanannya.", "img/samosir.jpg",
 hero("Destinasi", "Danau, gunung, hutan dan kota tua. Semuanya bisa dimulai dari Medan.", "samosir", h1="Destinasi Sumatera Utara", kecil=True)
 + band('<h2 class="vh">Daftar destinasi</h2>' + grid([kdes(d) for d in DESTINASI] + [kartu("paket/domestik.html", "borobudur", "Tujuan lain", "Ingin ke daerah lain di Indonesia atau ke luar negeri? Sebutkan tujuannya.", "Sesuai permintaan")]) + '<p class="note" style="margin-top:20px">Waktu tempuh adalah perkiraan dan bergantung pada rute serta lalu lintas.</p>') + AJAK)
for d in DESTINASI:
    page(f'destinasi/{d["u"]}.html', "Wisata " + d["t"], d["lead"], f'img/{d["img"]}.jpg',
     hero(d["t"], d["lead"], d["img"], d["chips"], ("destinasi.html", "Destinasi")) + detail([
      sec(f'Mengenal {d["t"]}', par(d["isi"])), sec("Tempat menarik", tempat(d["tempat"], d["u"])), sec("Yang bisa dilakukan", ticks(d["kegiatan"])),
      sec("Tips berkunjung", ticks(d["tips"], "ticks one") + '<p class="note">Waktu tempuh adalah perkiraan. Jadwal dan kondisi di lapangan dapat berubah.</p>')], form("tour", "Rencanakan perjalanan", "Saya mau ke: " + d["t"], F_TOUR))
     + band(head("Paket terkait", f'Paket yang cocok') + grid([kpaket(u) for u in d["paket"]]), True)
     + band(head("Jelajahi juga", "Destinasi lainnya") + grid([kdes(x) for x in DESTINASI if x is not d][:3])))

# ---------- panduan ----------
kpan = lambda a: kartu(f'panduan/{a["u"]}.html', a["img"], a["t"], a["d"]).replace("Lihat detail", "Baca panduan")
page("panduan.html", "Panduan Perjalanan", "Panduan singkat sebelum berlibur ke Sumatera Utara: rute, sewa mobil dan persiapan.", "img/sibayak.jpg",
 hero("Panduan", "Hal yang berguna diketahui sebelum Anda berangkat.", "sibayak", h1="Panduan perjalanan", kecil=True) + band('<h2 class="vh">Daftar panduan</h2>' + grid([kpan(a) for a in PANDUAN])) + AJAK)
for a in PANDUAN:
    page(f'panduan/{a["u"]}.html', a["t"], a["d"], f'img/{a["img"]}.jpg', hero(a["t"], a["d"], a["img"], induk=("panduan.html", "Panduan"))
     + '<div class="band"><article class="wrap baca">' + (sec("Dua rute di peta", peta([("jalan", ["medan", "parapat"]), ("jalan2", ["medan", "berastagi", "sipiso", "parapat"])], "Peta dua rute dari Medan ke Danau Toba", False) + '<p class="legenda"><span class="a">Lewat Parapat</span><span class="b">Lewat Berastagi</span></p><p class="note">Peta skematis, garisnya bukan jalur jalan sebenarnya.</p>') if a["u"] == "medan-ke-danau-toba" else "") + "".join(sec(h, par([t])) for h, t in a["isi"]) + '<p class="note" style="margin-top:32px">Waktu tempuh, cuaca dan aturan dapat berubah. Pastikan kembali menjelang keberangkatan.</p></article></div>'
     + band(head("Paket terkait", "Siap berangkat?") + grid([kpaket(u) for u in a["paket"]]), True)
     + band(head("Baca juga", "Panduan lainnya") + grid([kpan(x) for x in PANDUAN if x is not a])))

# ---------- informasi ----------
idx = open("index.html", encoding="utf-8").read()
visi = re.search(r'<div class="wrap vm">(.*?)</div></section>', idx, re.S)[1]
ALASAN = [("clock", "Berpengalaman sejak 2016", "Memiliki pengalaman dalam melayani kebutuhan transportasi dan perjalanan wisata."), ("shield", "Terpercaya", "Dipercaya pelanggan dan mitra travel agent dalam maupun luar negeri."), ("users", "Layanan profesional", "Mengutamakan kualitas pelayanan dan kenyamanan pelanggan."), ("map", "Layanan fleksibel", "Solusi perjalanan untuk pribadi, keluarga, bisnis maupun rombongan."), ("tag", "Harga kompetitif", "Pilihan layanan yang dapat disesuaikan dengan kebutuhan dan anggaran."), ("chat", "Pelayanan responsif", "Siap membantu kebutuhan perjalanan dan konsultasi pelanggan.")]
page("tentang.html", "Tentang Kami", "PT Dragon Trans Wisata Medan, perusahaan jasa transportasi dan perjalanan wisata di Medan sejak 2016.", "img/samosir.jpg",
 hero("Tentang kami", "Perusahaan jasa transportasi dan perjalanan wisata di Kota Medan sejak 2016.", "danau-toba", h1="PT Dragon Trans Wisata Medan", kecil=True)
 + '<section class="band"><div class="wrap duo"><img class="kuas" src="img/samosir.jpg" alt="Rumah adat Batak di Samosir" loading="lazy"><div><p class="kick">Profil perusahaan</p><h2>Solusi perjalanan dari Kota Medan</h2>' + "".join(f'<p class="lead">{e(t)}</p>' for t in ["PT Dragon Trans Wisata Medan merupakan perusahaan jasa transportasi dan perjalanan wisata (travel agent) terpercaya yang berlokasi di Kota Medan, Sumatera Utara. Berdiri sejak tahun 2016, kami telah mendapatkan kepercayaan dari berbagai pelanggan serta mitra travel agent, baik dari dalam maupun luar negeri.", "Kami hadir sebagai solusi perjalanan bagi individu, keluarga, perusahaan, maupun rombongan wisata. Mulai dari transportasi harian, perjalanan bisnis, penjemputan bandara, hingga wisata domestik dan internasional.", "Kepuasan pelanggan adalah prioritas kami. Kami terus berupaya menjadi mitra perjalanan yang dapat diandalkan."]) + "</div></div></section>"
 + f'<section class="band deals-band"><div class="wrap vm">{visi}</div></section>'
 + band(head("Mengapa memilih kami", "Perjalanan di tangan yang tepat") + '<div class="why">' + "".join(f'<div class="sv"><i data-i="{i}"></i><h3>{e(t)}</h3><p>{e(x)}</p></div>' for i, t, x in ALASAN) + "</div>") + AJAK)

butuh = {"rental": [m["t"] for m in LAYANAN], "tour": [p["t"] for p in PAKET] + ["Paket custom"]}
sel = '<label>Kebutuhan<select id="a-need" data-l="Kebutuhan">' + "".join(f'<optgroup label="{l}">' + "".join(f'<option data-k="{k}">{e(t)}</option>' for t in butuh[k]) + "</optgroup>" for k, l in [("rental", "Rental Mobil"), ("tour", "Paket Tour &amp; Wisata")]) + "</select></label>"
page("kontak.html", "Kontak", "Hubungi Dragon Trans Wisata Medan: rental mobil 0813-2211-2806, paket tour & wisata 0821-6769-6575.", "img/danau-toba.jpg",
 hero("Kontak", "Pilih nomor sesuai kebutuhan, atau isi form dan kami arahkan ke admin yang tepat.", "toba-pagi", h1="Hubungi kami", kecil=True)
 + f'''<section class="band"><div class="wrap two"><div><p class="kick">WhatsApp</p><h2>Bicara langsung dengan admin</h2>
  <div class="kont"><a data-wa="rental" data-msg="saya mau tanya rental mobil." target="_blank" rel="noopener"><i data-i="car"></i><span>Rental Mobil<b>0813-2211-2806</b></span></a><a data-wa="tour" data-msg="saya mau tanya paket tour &amp; wisata." target="_blank" rel="noopener"><i data-i="mountain"></i><span>Paket Tour &amp; Wisata<b>0821-6769-6575</b></span></a></div>
  <h3 style="margin-top:32px">Lokasi</h3><p>Kota Medan, Sumatera Utara</p>
  <h3>Media sosial</h3><ul class="polos"><li><a href="https://www.instagram.com/dragon_trans_wisata/" target="_blank" rel="noopener">Instagram @dragon_trans_wisata</a></li><li><a href="https://www.tiktok.com/@dragontranswisata" target="_blank" rel="noopener">TikTok @dragontranswisata</a></li><li>Facebook: Dragon Trans &amp; Tour</li></ul>
  <h3>Supaya cepat dibalas</h3>{ticks(["Tanggal perjalanan", "Jumlah orang", "Titik jemput dan tujuan", "Permintaan khusus"])}</div>
  {form("", "Kirim pertanyaan", "Saya mau bertanya", sel + F_TOUR, False)}</div></section>''')

page("tanya-jawab.html", "Tanya Jawab", "Jawaban seputar pemesanan, rental mobil dan paket wisata Dragon Trans Wisata Medan.", "img/danau-toba.jpg",
 hero("Tanya jawab", "Yang paling sering ditanyakan sebelum memesan.", "toba-caldera", kecil=True)
 + '<div class="band"><div class="wrap baca">' + "".join(sec(h, f'<div style="margin-top:14px">{faq(q, False)}</div>') for h, q in FAQ) + "</div></div>" + AJAK)

page("galeri.html", "Galeri Foto", "Foto Danau Toba, Samosir, Berastagi, Bukit Lawang dan Kota Medan.", "img/samosir.jpg",
 hero("Galeri", "Sekilas tempat yang bisa Anda kunjungi.", "toba-senja", h1="Galeri foto", kecil=True)
 + band('<div class="gal">' + "".join(f'<button type="button" data-src="img/{i}.jpg"><img src="img/{i}.jpg" alt="" loading="lazy"><span>{e(t)}</span></button>' for i, t in GALERI) + '</div><p class="note" style="margin-top:20px">Foto destinasi sebagai ilustrasi. Sumbernya ada di <a href="kredit-foto.html">kredit foto</a>.</p>')
 + '<dialog class="lb" id="lb" aria-label="Foto"><button type="button" id="lb-x" aria-label="Tutup">×</button><img src="img/danau-toba.jpg" alt="" loading="lazy"><p></p></dialog>' + AJAK)

def teks(path, judul, lead, data):
    page(path, judul, lead, "img/danau-toba.jpg", f'<section class="carhero polos"><div class="wrap">{crumb(judul)}<h1>{e(judul)}</h1><p class="lead">{e(lead)}</p></div></section><div class="band"><div class="wrap baca">' + "".join(sec(h, '<ul class="butir">' + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>") for h, xs in data) + '<p style="margin-top:36px"><a class="btn" href="kontak.html">Tanya admin</a></p></div></div>')
teks("syarat.html", "Syarat pemesanan", "Baca sebentar sebelum memesan, supaya perjalanan Anda berjalan lancar.", SYARAT)
teks("privasi.html", "Kebijakan privasi", "Bagaimana data Anda dipakai saat menghubungi kami lewat website ini.", PRIVASI)

page("kredit-foto.html", "Kredit foto", "Sumber dan lisensi foto destinasi di website ini.", "img/danau-toba.jpg",
 f'<section class="carhero polos"><div class="wrap">{crumb("Kredit foto")}<h1>Kredit foto</h1><p class="lead">Foto berikut berasal dari Wikimedia Commons, dipotong dan diperkecil. Terima kasih kepada para fotografer.</p></div></section><div class="band"><div class="wrap kredit">'
 + "".join(f'<div><img src="img/{k}.jpg" alt="" loading="lazy"><p><b>{e(f["nama"])}</b><a href="{e(f["page"])}" target="_blank" rel="noopener">{e(f["artist"])}</a> · ' + (f'<a href="{f["licurl"]}" target="_blank" rel="noopener">{e(f["lic"])}</a>' if f["licurl"] else e(f["lic"])) + "</p></div>" for k, f in FOTO.items()) + "</div></div>")

page("404.html", "Halaman tidak ditemukan", "Halaman yang Anda cari tidak ada.", "img/danau-toba.jpg",
 f'<section class="carhero polos"><div class="wrap"><h1>Halaman tidak ditemukan</h1><p class="lead">Alamatnya mungkin berubah. Coba mulai dari salah satu halaman ini.</p><div class="cta"><a class="btn" href="index.html">Beranda</a><a class="btn ghost" href="paket.html">Paket tour</a><a class="btn ghost" href="rental-mobil.html">Rental mobil</a></div></div></section>', noindex=True, akar="/" + SITE.split("/", 3)[3])

# ---------- beranda: header, footer, panduan ----------
def ganti(s, awal, akhir, baru):
    i = s.index(awal); j = s.index(akhir, i) + len(akhir)
    return s[:i] + baru + s[j:]
idx = ganti(idx, '<div class="topbar"', "</header>", header("index.html", "#pesan").replace('href="index.html"', 'href="./"'))
i = idx.index('<footer class="band">'); j = idx.index('<script src="js/site.js">')
idx = idx[:i] + footer().replace('href="index.html"', 'href="./"') + "\n" + idx[j:]
idx = ganti(idx, "<!--PANDUAN-->", "<!--/PANDUAN-->", "<!--PANDUAN-->" + grid([kpan(a) for a in PANDUAN]) + "<!--/PANDUAN-->")
idx = ganti(idx, "<!--RUTE-->", "<!--/RUTE-->", "<!--RUTE-->" + grid([kpaket(u) for u in ("danau-toba", "berastagi-1-hari", "bukit-lawang-2-hari")]) + "<!--/RUTE-->")
open("index.html", "w", encoding="utf-8").write(wa(idx))

open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in [""] + HALAMAN) + "</urlset>\n")
print(len(HALAMAN) + 2, "halaman termasuk beranda dan 404")
