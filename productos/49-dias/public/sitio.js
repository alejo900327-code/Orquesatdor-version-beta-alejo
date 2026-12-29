{
// Origen de la visita hacia Hotmart (parámetro sck), para saber qué anuncio trajo cada venta.
const q=new URLSearchParams(location.search),lim=v=>String(v||'').replace(/[^\w-]/g,'').slice(0,24);
let o=['utm_source','utm_campaign','utm_content'].map(k=>lim(q.get(k))).filter(Boolean).join('_');
try{if(o)sessionStorage.setItem('d49o',o);else o=sessionStorage.getItem('d49o')||''}catch{}
for(const a of document.querySelectorAll('[data-pago]')){
 if(PAGO){const u=new URL(PAGO);u.searchParams.set('sck',o||'directo');a.href=u;a.addEventListener('click',()=>window.fbq&&fbq('trackCustom','ClicComprar'))}
 else a.addEventListener('click',e=>{e.preventDefault();const n=document.getElementById('aviso');n.hidden=false;clearTimeout(n.t);n.t=setTimeout(()=>n.hidden=true,3500)})}
for(const a of document.querySelectorAll('[data-pago-casa]')){if(PAGO_CASA)a.href=PAGO_CASA;else a.addEventListener('click',e=>{e.preventDefault();document.getElementById('aviso').hidden=false})}
for(const e of document.querySelectorAll('[data-contacto]'))e.textContent=CONTACTO||'(correo de soporte por definir)';
// Hotmart envía la visita al pago y la compra con el mismo píxel: aquí no se repiten.
if(PIXEL){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init',PIXEL);fbq('track','PageView')}
// Práctica de muestra
const box=document.getElementById('muestra');if(box){let i=1,k=-1,used=false;
 const draw=()=>{const m=MUESTRA[i];box.innerHTML=`<div class="opts" role="group" aria-label="Qué te pesa">${MUESTRA.map((x,j)=>`<button data-m="${j}" aria-pressed="${j===i}">${x.t}</button>`).join('')}</div><h3>${m.h}</h3><p>${m.p}</p><p class="lab">${m.l}</p><div class="opts">${m.o.map((x,j)=>`<button data-k="${j}" aria-pressed="${j===k}">${x[0]}</button>`).join('')}</div>${k<0?'<p class="hint">Elige una respuesta y verás tu paso de hoy.</p>':`<div class="paso" role="status"><b>Tu paso de hoy</b><p>${m.o[k][1]}</p></div>`}`};
 box.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;if(d.m){i=+d.m;k=-1}else{k=+d.k;if(!used){used=true;window.fbq&&fbq('trackCustom','UsoMuestra')}}draw();box.querySelector(d.m?`[data-m="${d.m}"]`:`[data-k="${d.k}"]`).focus({preventScroll:true})});draw()}
}
