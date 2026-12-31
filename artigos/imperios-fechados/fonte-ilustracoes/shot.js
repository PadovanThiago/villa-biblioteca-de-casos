const {chromium}=require('playwright');
(async()=>{const dir=process.argv[2];const out=process.argv[3];const b=await chromium.launch();
for(const [f,w,h] of [['0-capa',2000,1000],['1-agua-salgada',2000,1125],['2-poroes-abertos',2000,1125],['3-tres-povos',2000,1125],['4-destinos-opostos',2000,1125],['5-ienaga',2000,1125],['6-dois-erros',2000,1125]]){
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1.2});await p.goto('file://'+dir+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:out+'/'+f+'.png'});await p.close();}
await b.close();})();
