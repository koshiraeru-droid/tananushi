const {chromium}=require('playwright');
const F='/tmp/fonts/node_modules/@fontsource/';const fs=require('fs');
function ff(fam,dir,file,ws){return ws.filter(w=>fs.existsSync(`${F}${dir}/files/${file}-${w}-normal.woff2`)).map(w=>`@font-face{font-family:"${fam}";font-weight:${w};src:url(file://${F}${dir}/files/${file}-${w}-normal.woff2)format('woff2')}`).join('')}
const fc=ff('Shippori Mincho B1','shippori-mincho-b1','shippori-mincho-b1-japanese',[500,600,700])+ff('Shippori Mincho','shippori-mincho','shippori-mincho-japanese',[400,500,600])+ff('Zen Kaku Gothic New','zen-kaku-gothic-new','zen-kaku-gothic-new-japanese',[400,500,700]);
(async()=>{const b=await chromium.launch();
 for(const [f,n,w] of [['index.html','home',1440],['index.html','home',390]]){
  const p=await b.newPage({viewport:{width:w,height:900}});
  await p.goto('file:///home/claude/tananushi/'+f);
  await p.addStyleTag({content:fc}); await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));
  await p.evaluate(async()=>{for(let y=0;y<9000;y+=500){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,80));}window.scrollTo(0,0);});
  await p.addStyleTag({content:'.rv,.rv-stagger>*,.shelf-wall .box,.hero .wide>*{opacity:1!important;transform:none!important;transition:none!important;animation:none!important}.pic img{transform:none!important}'});
  await p.waitForTimeout(500);
  await p.screenshot({path:`/home/claude/tananushi/_shot/${n}-${w}.png`,fullPage:true});
  await p.close();
 } await b.close(); console.log('done');})();
