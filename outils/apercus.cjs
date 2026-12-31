/* Images d'aperçu des liens (apercu/*.png), dessinées par partage/partage.js avec les textes de chaque page.
   Site servi sur http://127.0.0.1:8123 ; Chromium : variable CHROME ; playwright-core trouvé avec NODE_PATH. */
const {chromium}=require('playwright-core'),fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME,args:['--no-sandbox']}),p=await b.newPage();
for(const l of ['fr','en'])for(const [k,u] of [['accueil',''],['taille','taille/'],['medias','medias/'],['cout','cout/']]){
 await p.goto('http://127.0.0.1:8123/'+(l==='en'?'en/':'')+u);
 const d=await p.evaluate(async()=>{const d=document.getElementById('partage');await new Promise((ok,ko)=>{const s=document.createElement('script');s.src=d.dataset.js;s.onload=ok;s.onerror=ko;document.body.append(s)});
  const t=[...d.querySelectorAll('.par-tx span')].map(x=>x.textContent);
  return (await etCarte(document.createElement('canvas'),1200,630,{cle:d.dataset.c,sombre:false,titre:t[0],phrase:t[1],rubrique:t[2]||''})).toDataURL('image/png')});
 fs.writeFileSync(path.join(__dirname,'../apercu',k+'-'+l+'.png'),Buffer.from(d.split(',')[1],'base64'))}
await b.close()})();
