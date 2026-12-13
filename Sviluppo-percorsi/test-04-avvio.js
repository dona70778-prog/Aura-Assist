/* Viene iniettato in una copia di collaudo, non nel prototipo. */
(() => {
 const badge=document.createElement('p');
 badge.id='test-verdetto';
 const all=(s,p=document)=>[...p.querySelectorAll(s)], one=(s,p=document)=>p.querySelector(s);
 const assert=(condition,info)=>{if(!condition)throw Error(info);};
 let count=0;
 try {
  assert(all('[id]').length===new Set(all('[id]').map(x=>x.id)).size,'ID duplicati');
  assert(all('header img').every(i=>i.complete && i.naturalWidth>0),'Logo non caricato');
  for(const tab of all('[data-plate-nav]')){
   tab.click();
   const tabs=all('.plate').filter(p=>!p.hidden);
   assert(tabs.length===1 && tabs[0].id===tab.dataset.plateNav,'Cambiamento diagnosi');
   const p=tabs[0], points=all('.legend button',p), answers=()=>all('.answers button',p);
   assert(points.length===3,'Tappe');
   const state=i=>{
    const v=all('[data-visual]',p).filter(el=>!el.hidden);
    assert(v.length===1 && v[0].dataset.visual==String(i),'Illustrazione della tappa');
    assert(one('[data-prev]',p).disabled===(i===0),'Stato indietro');
    assert(points[i].getAttribute('aria-pressed')==='true','Progressione');
    assert(one('svg use',v[0]).getBBox().width>0,'Immagine non renderizzata');
   };
   for(let i=0;i<points.length;i++){
    points[i].click(); state(i);
    for(let n=0;n<answers().length;n++){
     points[i].click();answers()[n].click();
     const res=one('.next',p);
     assert(!res.hidden && one('h3',res).textContent.trim(),'Esito mancante');count++;
    }
   }
   one('[data-prev]',p).click();state(1);
   one('[data-reset],#reset',p).click();state(0);
   if(p.id==='tavola-freddo'){
    points[2].click();
    const [a,b]=all('[data-temp]',p);
    function input(el,val){el.value=val;el.dispatchEvent(new Event('input'));}
    input(a,'27,5');input(b,'25');
    assert(one('[data-out=delta]',p).textContent.includes('2,5 °C'),'Differenza');
    input(b,'');assert(!one('[data-out=delta]',p).textContent.includes('°C'),'Campo vuoto');
   }
   assert(document.documentElement.scrollWidth<=document.documentElement.clientWidth,'Scorrimento orizzontale');
  }
  one('[data-plate-nav]').click();
  one('#legend button')?.click();
  one('#options button').click();
  one('#continue').click();
  assert(one('#step').textContent==='Verifica 2 di 3','Continua');
  one('#reset').click();window.scrollTo(0,0);
  one('[data-plate-nav="tavola-avvio"]').click();
  const a=one('#tavola-avvio');
  assert(one('[data-out=step]',a).textContent==='Verifica 1 di 3','Avvio prima tappa');
  all('.answers button',a)[1].click();one('[data-next]',a).click();
  assert(one('[data-out=step]',a).textContent==='Verifica 2 di 3','Comando verso attesa');
  all('.answers button',a)[1].click();one('[data-next]',a).click();
  assert(one('[data-out=step]',a).textContent==='Verifica 3 di 3','Attesa verso spia');
  all('.answers button',a)[2].click();
  assert(one('[data-next]',a).hidden && one('[data-out=resultTitle]',a).textContent==='Non riprovare','Uscita protezione');
  one('[data-reset]',a).click();window.scrollTo(0,0);
  assert(count===32,'Esiti attesi 32, esiti visti '+count);
  badge.textContent='PASS '+count+' esiti; 12 illustrazioni; indietro, continua, riavvio e ΔT; larghezza '+innerWidth;
 } catch(e){badge.textContent='FAIL '+e.message;}
 document.body.append(badge);
})();
