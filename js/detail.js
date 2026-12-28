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
const c=$('cari');
if(c){
  const urut=['lama','siapa','suasana'],kartu=[...document.querySelectorAll('.pk[data-cocok]')],h=$('hasil');
  const gambar=()=>{
    const pilih=urut.map(n=>c.elements[n].value?c.querySelector(`[name=${n}]:checked`):null);
    if(!pilih.some(Boolean)){h.hidden=true;return}
    const daftar=kartu.map(k=>{
      const isi=k.dataset.cocok.split('|').map(x=>x.split(' ')),pas=pilih.map((p,i)=>p&&isi[i].includes(p.value)?p.nextElementSibling.textContent:null);
      return{k,pas:pas.filter(Boolean),nilai:(pas[0]?2:0)+(pas[1]?1:0)+(pas[2]?3:0),suasana:!pilih[2]||pas[2]};
    }).filter(x=>x.suasana&&x.pas.length).sort((a,b)=>b.nilai-a.nilai).slice(0,3);
    const g=h.querySelector('.pks');g.replaceChildren();
    daftar.forEach(({k,pas})=>{const x=k.cloneNode(true);x.hidden=false;x.removeAttribute('data-g');x.removeAttribute('data-cocok');
      const s=document.createElement('p');s.className='pas';pas.forEach(t=>{const b=document.createElement('span');b.textContent=t;s.append(b)});x.querySelector('.in').insertBefore(s,x.querySelector('.go'));g.append(x)});
    h.querySelector('a.green').href=waLink('tour','saya sedang mencari paket wisata.\n'+['Lama','Peserta','Suasana'].map((t,i)=>`${t}: ${pilih[i]?pilih[i].dataset.t:'belum tahu'}`).join('\n')+'\nMohon sarannya.');
    h.hidden=false;
  };
  c.addEventListener('change',gambar);
  c.addEventListener('reset',()=>setTimeout(gambar));
  c.addEventListener('submit',e=>e.preventDefault());
  gambar();
}
document.querySelectorAll('[data-salin]').forEach(b=>b.addEventListener('click',async()=>{
  const s=b.nextElementSibling;
  try{await navigator.clipboard.writeText(b.dataset.salin);s.firstElementChild.hidden=false}catch{s.textContent=b.dataset.salin}
}));
}
