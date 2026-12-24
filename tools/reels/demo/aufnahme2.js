// Woche 4: neue Beispiel-Seiten aufnehmen: node aufnahme2.js ZIELORDNER
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
for(const n of ['zimmerei_a','zimmerei_b','kueche_1','kueche_2','kueche_3','fahrschule_a','fahrschule_b']){await p.goto('file://'+__dirname+'/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:process.argv[2]+'/'+n+'.png',fullPage:true});}
await b.close()})();
