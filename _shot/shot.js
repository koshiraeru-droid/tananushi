const {chromium}=require('playwright');
const F='/tmp/fonts/node_modules/@fontsource/';
const fs=require('fs');
function ff(fam,dir,file,ws){return ws.filter(w=>fs.existsSync(`${F}${dir}/files/${file}-${w}-normal.woff2`)).map(w=>`@font-face{font-family:"${fam}";font-weight:${w};src:url(file://${F}${dir}/files/${file}-${w}-normal.woff2)format('woff2')}`).join('')}
const fc=ff('Shippori Mincho B1','shippori-mincho-b1','shippori-mincho-b1-japanese',[500,600,700])
 +ff('Shippori Mincho','shippori-mincho','shippori-mincho-japanese',[400,500,600])
 +ff('Zen Kaku Gothic New','zen-kaku-gothic-new','zen-kaku-gothic-new-japanese',[400,500,700]);
(async()=>{const b=await chromium.launch();
 for(const [f,n,w] of [['index.html','home',1440],['index.html','home',390],['welcome.html','welcome',1440],['legal.html','legal',390]]){
  const p=await b.newPage({viewport:{width:w,height:900}});
  await p.goto('file:///home/claude/tananushi/'+f);
  await p.addStyleTag({content:fc}); await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(400);
  await p.screenshot({path:`/home/claude/tananushi/_shot/${n}-${w}.png`,fullPage:true});
  await p.close();
 } await b.close(); console.log('done');})();
