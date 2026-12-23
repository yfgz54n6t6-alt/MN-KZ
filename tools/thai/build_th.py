import json,sys,unicodedata
sys.path.insert(0,'.')
import th1,th2,th3
from th4 import MODS,TESTS
from th1 import L
from th5 import EXTRA
for l in L:l['sent']=l['sent']+EXTRA.get(l['id'],[])
for m in MODS:
    if m['script']:m['sent']=[x for x in m['sent'] if ' ' in x[1]]
N=lambda x:unicodedata.normalize('NFC',x) if isinstance(x,str) else x
def nz(o):
    if isinstance(o,str):return N(o)
    if isinstance(o,list):return [nz(x) for x in o]
    if isinstance(o,tuple):return [nz(x) for x in o]
    if isinstance(o,dict):return {k:nz(v) for k,v in o.items()}
    return o
THS={}
def reg(th,rom):
    rom=N(rom);th=N(th)
    if rom in THS and THS[rom]!=th: print('CONFLICT',rom,THS[rom],th)
    THS[rom]=th
out=["DS='th';\n/* ===== Basic Thai – for travellers. Latin spelling with tone marks; Thai script only in the script module. Based on Peace Corps Thailand “Basic Introduction to Thai Language” (2005), expanded. ===== */\n"]
for l in L:
    for v in l['vocab']:reg(v[0],v[1])
    for x in l['sent']:reg(x[0],x[1])
    o={'id':l['id'],'book':'H','n':l['n'],'code':str(l['n']),'mod':l['mod'],'modt':l['modl'],'icon':l['icon'],'title':l['title'],'mn':l['sub'],'tags':l['tags'],
       'grammar':l['grammar'],'vocab':[[v[1],v[2]] for v in l['vocab']],'sent':[[x[1],x[2],x[3] if len(x)>3 else '🇹🇭'] for x in l['sent']]}
    if l['pc']:o['pc']=l['pc']
    out.append('LESSON('+json.dumps(nz(o),ensure_ascii=False)+');\n')
for m in MODS:
    for v in m['vocab']:reg(v[0],v[1])
    for x in m['sent']:reg(x[0],x[1])
    o={'id':m['id'],'icon':m['icon'],'title':m['title'],'sub':m['sub'],'cross':True,'lessons':[],'intro':m['intro'],'sections':m['sections'],
       'vocab':[[v[1],v[2]] for v in m['vocab']],'sent':[[x[1],x[2],x[3] if len(x)>3 else '🇹🇭'] for x in m['sent']],'mc':m['mc']}
    if m['script']:o['script']=True
    out.append('MODULE('+json.dumps(nz(o),ensure_ascii=False)+');\n')
for tid,n,title,a,b,qs in TESTS:
    o={'id':tid,'book':'H','n':n,'title':title,'from':a,'to':b,'mc':[{'q':q,'o':op,'a':k} for q,op,k in qs]}
    out.append('TEST('+json.dumps(nz(o),ensure_ascii=False)+');\n')
out.append('THX('+json.dumps(nz(THS),ensure_ascii=False)+');\n')
open('th_data.js','w').write(''.join(out))
json.dump(THS,open('th_map.json','w'),ensure_ascii=False)
print(len(L),'lessons',len(MODS),'modules',len(THS),'texts',sum(len(l['sent']) for l in L),'sentences',sum(len(l['vocab']) for l in L),'vocab')
