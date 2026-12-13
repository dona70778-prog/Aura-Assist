from pathlib import Path
from hashlib import sha256
from PIL import Image,ImageOps
import json,re,shutil
from english_maps import generate,nav,read_cases
root=Path(__file__).resolve().parents[1]
src=root/'App-Android/assets'
out=root/'docs/iphone'
out.mkdir(parents=True,exist_ok=True)
for path in ('index.html','home.js','home.css','language.js'):
 shutil.copyfile(Path(__file__).parent/path,out/path)
shutil.copytree(src/'mappe-stile',out/'mappe-stile',dirs_exist_ok=True)
def add_home(orig,dest,home,other,lang):
 s=orig.read_text(encoding='utf-8')
 m=re.search(r'<body\b[^>]*>',s,re.I)
 assert m,orig
 # Old copies of the home page still link to this Italian index for both languages.
 if lang=='it' and dest.parent.name=='mappe-stile' and dest.name=='index.html':
  s=s.replace('</head>', '''<script>
try {
 if (localStorage.getItem('aura-web-language') === 'en') location.replace('./index-en.html');
} catch {}
</script>
</head>''',1)
  m=re.search(r'<body\b[^>]*>',s,re.I)
 dest.write_text(s[:m.end()]+nav(home,other,lang)+s[m.end():],encoding='utf-8')
for lang,name,other in (('it','catalogo-15.html','catalogo-15-en.html'),('en','catalogo-15-en.html','catalogo-15.html')):
 add_home(src/name,out/name,'./',other,lang)
for orig in sorted((src/'mappe-stile').glob('*.html')):
 add_home(orig,out/'mappe-stile'/orig.name,'../',orig.stem+'-en.html','it')
generate(src/'mappe-stile',out/'mappe-stile',read_cases(src/'catalogo-15-en.html'))
im=Image.open(root/'Grafica/Aura-Assist-logo-metallizzato.png').convert('RGB')
for name,dim in (('touch.png',180),('icon-192.png',192),('icon-512.png',512)):
 ImageOps.fit(im,(dim,dim),Image.Resampling.LANCZOS).save(out/name,optimize=True)
manifest={'id':'./','name':'Aura Assist','short_name':'Aura Assist','lang':'it','start_url':'./','scope':'./','display':'standalone','background_color':'#f1f7fb','theme_color':'#102b4b','icons':[{'src':f'./icon-{size}.png','sizes':f'{size}x{size}','type':'image/png','purpose':'any'} for size in (192,512)]}
(out/'manifest.webmanifest').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
files=sorted(p for p in out.rglob('*') if p.is_file() and p.name!='sw.js')
h=sha256()
for p in files:
 h.update(p.relative_to(out).as_posix().encode());h.update(p.read_bytes())
assets=['./']+['./'+p.relative_to(out).as_posix() for p in files]
worker="""'use strict';
const prefix='aura-assist-iphone-';
const cacheName=prefix+'__VERSION__';
const files=__FILES__;
const allowed=new Set(files.map(path=>new URL(path,self.registration.scope).href));
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(cacheName);
 try{await cache.addAll(files.map(path=>new Request(path,{cache:'reload'})));}
 catch(error){await caches.delete(cacheName);throw error;}
 await self.skipWaiting();
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
 for(const key of await caches.keys())if(key.startsWith(prefix)&&key!==cacheName)await caches.delete(key);
 await self.clients.claim();
})()));
self.addEventListener('fetch',event=>{
 if(event.request.method!=='GET'||!allowed.has(event.request.url))return;
 event.respondWith((async()=>{
  const cache=await caches.open(cacheName);
  return await cache.match(event.request)||fetch(event.request);
 })());
});
"""
(out/'sw.js').write_text(worker.replace('__VERSION__',h.hexdigest()[:14]).replace('__FILES__',json.dumps(assets)),encoding='utf-8')
print(f'{len(assets)} offline URLs; {sum(p.stat().st_size for p in files)} bytes')
