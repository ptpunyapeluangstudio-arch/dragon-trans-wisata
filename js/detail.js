/* Halaman selain beranda: form WhatsApp, saringan paket, galeri */
{
const f=$('ask');
if(f)f.addEventListener('submit',e=>{
  e.preventDefault();
  const k=f.dataset.k||$('a-need').selectedOptions[0].dataset.k;
  const isi=[...f.querySelectorAll('[data-l]')].map(x=>`${x.dataset.l}: ${x.value||'-'}`).join('\n');
  const t=`saya ${$('a-name').value}.\n${f.dataset.subject}\n${isi}`;
  const m=$('a-msg');m.style.display='block';
  m.textContent=`Pesan siap dikirim ke WhatsApp ${WA[k].t}:\n\nHalo Dragon Trans Wisata, ${t}`;
  const a=document.createElement('a');a.href=waLink(k,t);a.target='_blank';a.rel='noopener';a.className='btn';a.style.marginTop='10px';a.textContent='Buka WhatsApp';
  m.append(document.createElement('br'),a);
});
const s=$('saring');
if(s)s.addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b)return;
  s.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
  document.querySelectorAll('.pk[data-g]').forEach(x=>{x.hidden=b.dataset.g!=='semua'&&x.dataset.g!==b.dataset.g});
});
const d=$('lb');
if(d){
  document.querySelectorAll('.gal button').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');d.querySelector('img').src=i.src;const t=b.textContent.trim();d.querySelector('img').alt=t;d.querySelector('p').textContent=t;d.showModal()}));
  $('lb-x').addEventListener('click',()=>d.close());
  d.addEventListener('click',e=>{if(e.target===d)d.close()});
}
}
