'use strict';
let lang='it', banner='initial';
function restoreLanguage(){try{lang=localStorage.getItem('aura-web-language')==='en'?'en':'it';}catch{}}
restoreLanguage();
const text={initial:['Connessione necessaria al primo avvio.','An internet connection is needed on first launch.'],loading:['Preparazione dei contenuti offline…','Preparing offline content…'],ready:['Cataloghi e mappe pronti anche senza rete.','Catalogues and maps are ready offline.'],failed:['Offline non ancora pronto. Riapri Aura Assist quando sei online.','Offline setup is not ready. Reopen online to try again.']};
const status=document.getElementById('offline'), toggle=document.getElementById('lang');
function show(){document.documentElement.lang=lang;for(const e of document.querySelectorAll('[data-it]'))e.textContent=e.dataset[lang];toggle.textContent=lang==='it'?'EN':'IT';toggle.setAttribute('aria-label',lang==='it'?'English':'Italiano');document.getElementById('catalog').href=lang==='it'?'./catalogo-15.html':'./catalogo-15-en.html';document.getElementById('maps').href=lang==='it'?'./mappe-stile/index.html':'./mappe-stile/index-en.html';status.textContent=text[banner][lang==='it'?0:1];}
function state(v){banner=v;show();}
toggle.onclick=()=>{lang=lang==='it'?'en':'it';try{localStorage.setItem('aura-web-language',lang);}catch{}show();};
show();
window.addEventListener('pageshow',()=>{restoreLanguage();show();});
if('serviceWorker' in navigator){state('loading');navigator.serviceWorker.register('./sw.js').then(reg=>{if(reg.active)state('ready');const watch=w=>{if(!w)return;w.addEventListener('statechange',()=>{if(w.state==='activated')state('ready');if(w.state==='redundant'&&!reg.active)state('failed');});};watch(reg.installing);reg.addEventListener('updatefound',()=>watch(reg.installing));return navigator.serviceWorker.ready;}).then(()=>state('ready')).catch(()=>state('failed'));}