const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const l of ['mn','kz']){await p.goto('about:blank');await p.goto('file:///home/claude/mn-kz/index.html#review-'+l);await p.reload();await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const out=[];const seen=new Set();const all=LESSONS.flatMap(l=>l.sent||[]).concat(MODULES.flatMap(m=>m.sent||[]));all.forEach(s=>{if(seen.has(s[0]))return;seen.add(s[0]);const c=makeTiles(s[0]).tiles.map(t=>t.text||t);const a=altOrders(c);const cs=c.map(w=>{const x=(LANG==='kz'?kzCase(w,false):mnCase(w,'',false));return x?x.cat+(x.pron?'*':''):'-'});out.push({s:s[0],en:s[1],c,cs,a:a.map(x=>x.join(' '))})});return {lang:LANG,out}});
fs.writeFileSync('/home/claude/work/corpus_'+l+(process.argv[2]||'')+'.json',JSON.stringify(r.out));console.log(l,r.out.length,r.out.filter(x=>x.a.length).length)}
await b.close()})();
