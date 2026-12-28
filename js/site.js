/* Dipakai semua halaman: nomor WhatsApp, ikon, tombol chat */
/* ---------- kontak: dua nomor WhatsApp ---------- */
const WA={rental:{n:'6281322112806',t:'0813-2211-2806'},tour:{n:'6282167696575',t:'0821-6769-6575'}};
const waLink=(k,t)=>'https://wa.me/'+WA[k].n+'?text='+encodeURIComponent('Halo Dragon Trans Wisata, '+t);
const $=id=>document.getElementById(id);
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth';

/* ---------- icons ---------- */
const I={
  users:'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
  bag:'<rect x="5" y="7" width="14" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M9 11v5M15 11v5M8 20v1M16 20v1"/>',
  clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  tag:'<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4Z"/><circle cx="7.5" cy="7.5" r="1.2"/>',
  plane:'<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2Z"/>',
  wallet:'<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
  map:'<path d="M14.1 6.3 9.9 4.2a2 2 0 0 0-1.8 0L3.6 6.4A1 1 0 0 0 3 7.3v12.1a1 1 0 0 0 1.4.9l3.7-1.9a2 2 0 0 1 1.8 0l4.2 2.1a2 2 0 0 0 1.8 0l4.5-2.2a1 1 0 0 0 .6-.9V5.3a1 1 0 0 0-1.4-.9l-3.7 1.9a2 2 0 0 1-1.8 0Z"/><path d="M15 6.8v14M9 3.2v14"/>',
  key:'<path d="m15.5 7.5 2.3 2.3a1 1 0 0 0 1.4 0l2.1-2.1a1 1 0 0 0 0-1.4L19 4M21 2l-9.6 9.6"/><circle cx="7.5" cy="15.5" r="5.5"/>',
  chat:'<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
  shield:'<path d="M20 13c0 5-3.5 7.5-7.7 9a1 1 0 0 1-.7 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1Z"/><path d="m9 12 2 2 4-4"/>',
  mountain:'<path d="m2 20 6.5-10.5 4 6 3-4L22 20Z"/><circle cx="17" cy="5.5" r="2.2"/>',
  car:'<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
  wheel:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.2"/><path d="M3.5 10.5c5-1.6 12-1.6 17 0M12 14.2V21M10 13.2l-6 3.6M14 13.2l6 3.6"/>',
  scooter:'<circle cx="5.5" cy="17" r="2.5"/><circle cx="18.5" cy="17" r="2.5"/><path d="M8 17h8.2M18.5 14.5 15.5 5H13M3 14c.4-2.3 2.3-4 4.7-4H11l1 3.5h4.2"/>'
};
I.cal='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>';
I.pin='<path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>';
I.globe='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9S14.6 18.4 12 21c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3Z"/>';
const ico=k=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[k]}</svg>`;
document.querySelectorAll('[data-i]').forEach(e=>{e.innerHTML=ico(e.dataset.i)});
document.querySelectorAll('[data-wa]').forEach(a=>{a.href=waLink(a.dataset.wa,a.dataset.msg)});

/* ---------- tombol WhatsApp ---------- */
const pop=o=>{$('wapop').hidden=!o;$('wa-float').setAttribute('aria-expanded',o)};
$('wa-float').addEventListener('click',()=>pop($('wapop').hidden));
document.addEventListener('click',e=>{if(!e.target.closest('#wa-float'))pop(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')pop(false)});

/* ---------- menu HP: meringkas sendiri bila menu tidak muat (juga saat diterjemahkan) ---------- */
{
const h=$('hdr'),muat=()=>{const buka=$('menu').classList.contains('open');h.classList.remove('ringkas');const w=h.firstElementChild;h.classList.toggle('ringkas',innerWidth<=1060||$('menu').scrollWidth>$('menu').clientWidth+1||w.scrollWidth>w.clientWidth+1);if(buka&&!h.classList.contains('ringkas'))$('menu').classList.remove('open')};
let t;const nanti=()=>{clearTimeout(t);t=setTimeout(muat,60)};
muat();addEventListener('resize',muat);document.fonts?.ready.then(muat);
new MutationObserver(nanti).observe(h.firstElementChild,{childList:true,subtree:true,characterData:true});
const b=$('burger'),m=$('menu'),buka=o=>{m.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
b.addEventListener('click',()=>buka(!m.classList.contains('open')));
document.addEventListener('click',e=>{if(!e.target.closest('#hdr')||e.target.closest('#menu a'))buka(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')buka(false)});
}

/* ---------- pilihan bahasa (Google Translate) ----------
   Skrip Google baru dimuat setelah pengunjung memilih bahasa lain.
   Pilihannya disimpan di cookie "googtrans" yang dibaca Google. */
{
const pilih=$('lang'),kode=()=>(document.cookie.match(/(?:^|; )googtrans=\/id\/([\w-]+)/)||[])[1]||'id';
const tandai=k=>{pilih.value=k;$('lang-kode').textContent=k.slice(0,2).toUpperCase()};
const hapus=()=>{
  const h='googtrans=; path=/; max-age=0',b=location.hostname.split('.');
  document.cookie=h;
  for(;b.length>1;b.shift())document.cookie=`${h}; domain=.${b.join('.')}`;
};
const muat=()=>{
  const d=document.createElement('div');d.id='gt';d.hidden=true;document.body.append(d);
  window.mulaiTerjemah=()=>new google.translate.TranslateElement({pageLanguage:'id',includedLanguages:[...pilih.options].map(o=>o.value).join(','),autoDisplay:false},'gt');
  const s=document.createElement('script');s.src='https://translate.google.com/translate_a/element.js?cb=mulaiTerjemah';
  s.onerror=()=>tandai('id');document.head.append(s);
};
if(![...pilih.options].some(o=>o.value===kode()))hapus();
tandai(kode());
if(kode()!=='id')muat();
pilih.addEventListener('change',()=>{
  const k=pilih.value,asal=kode()==='id';hapus();
  if(k!=='id')document.cookie=`googtrans=/id/${k}; path=/; max-age=31536000; samesite=lax`;
  if(asal&&k!=='id'){tandai(k);muat()}else location.reload();
});
}
