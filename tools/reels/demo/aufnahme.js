// Nimmt die Beispiel-Websites als Vollseiten-PNG auf (1080 px breit): node aufnahme.js ZIELORDNER
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
for(const n of ['makler_a','makler_b','kueche','fahrschule_a','fahrschule_b']){await p.goto('file://'+__dirname+'/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:process.argv[2]+'/'+n+'.png',fullPage:true});}
await b.close()})();
