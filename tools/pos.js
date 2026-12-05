const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const l of ['mn','kz']){await p.goto('about:blank');await p.goto('file:///home/claude/mn-kz/index.html#review-'+l);await p.reload();await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const cs=cxSets();const pos={};(_CORE||[]).forEach(e=>{pos[String(e[0]).toLowerCase()]=e[2]});Object.entries(POSXM).forEach(([k,v])=>{pos[k.toLowerCase()]=v});
 return {keys:Object.keys(cs),N:[...cs.N].slice(0,4000),V:[...cs.V],pos, src:String(cxSets).slice(0,1500)}});
fs.writeFileSync('/home/claude/work/pos_'+l+'.json',JSON.stringify(r));console.log(l,r.keys,r.N.length,r.V.length,Object.keys(r.pos).length);if(l==='mn')console.log(r.src)}
await b.close()})();
