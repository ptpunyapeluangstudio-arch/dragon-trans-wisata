/* Form di halaman detail: menyusun pesan WhatsApp ke nomor yang sesuai */
{
const f=$('ask');
f.addEventListener('submit',e=>{
  e.preventDefault();
  const isi=[...f.querySelectorAll('[data-l]')].map(x=>`${x.dataset.l}: ${x.value||'-'}`).join('\n');
  const t=`saya ${$('a-name').value}.\n${f.dataset.subject}\n${isi}`;
  const m=$('a-msg');m.style.display='block';
  m.textContent=`Pesan siap dikirim ke WhatsApp ${WA[f.dataset.k].t}:\n\nHalo Dragon Trans Wisata, ${t}`;
  const a=document.createElement('a');a.href=waLink(f.dataset.k,t);a.target='_blank';a.rel='noopener';a.className='btn';a.style.marginTop='10px';a.textContent='Buka WhatsApp';
  m.append(document.createElement('br'),a);
});
}
