import json,re,collections,os
RX=r"[А-ЯЁӨҮа-яёөүA-Za-z0-9]+(?:-[А-ЯЁӨҮа-яёөү]+)?"
def audhash(s):
    M=0xffffffff;imul=lambda a,b:(a*b)&M;h1=0xdeadbeef;h2=0x41c6ce57;b=s.encode('utf-16-le')
    for i in range(0,len(b),2):
        cu=int.from_bytes(b[i:i+2],'little');h1=imul(h1^cu,2654435761);h2=imul(h2^cu,1597334677)
    h1=imul(h1^(h1>>16),2246822507)^imul(h2^(h2>>13),3266489909);h2=imul(h2^(h2>>16),2246822507)^imul(h1^(h1>>13),3266489909)
    return '%08x%08x'%(h2&M,h1&M)
norm=lambda t:re.sub(r'\s+',' ',re.sub(r'[«»“”"]','',re.sub(r'\s*\([^)]*\)\s*$','',t.replace('*','')))).strip()
BD='/home/claude/mn-kz/bible/'
# --- English gloss dictionary
G=json.load(open(BD+'gloss-en.json'));D=json.load(open('en_map1.json'))
PM=dict(zip(json.load(open('parts_order.json')),[x for l in open('en2.txt').read().strip().split('\n') for x in l.split('¦')]))
P3=dict(zip(json.load(open('parts3_order.json')),[x for l in open('en3.txt').read().strip().split('\n') for x in l.split('¦')]))
W={a:b for a,b in D.items() if '-' not in a and '-' not in b and '(' not in a}
def comp(g):
    en=[]
    for p in g.split('-'):
        if p=='':en.append('');continue
        e=PM.get(p) or P3.get(p) or W.get(p) or (W.get(p.lower()) and W[p.lower()].capitalize()) or (PM.get(p.lower()) and PM[p.lower()].capitalize()) or (P3.get(p.lower()) and P3[p.lower()].capitalize()) or p
        en.append(e)
    v='-'.join(en)
    if g.startswith('det-å-'):v=re.sub(r'^it-to-','to-',v)
    if g.startswith('som-'):v=re.sub(r'^as-','who-',v)
    if g.startswith('den-som-'):v=re.sub(r'^that-as-','the-one-who-',v)
    if '-som-' in g:v=v.replace('-as-','-who-')
    return v
# --- headings
HM=dict(zip(json.load(open('heads2.json')),open('heads2_en.txt').read().strip().split('\n')))
import sys;sys.path.insert(0,'.');from heads_en import HE
HM.update(dict(zip(json.load(open('heads.json')),HE)))
WEBF={'mrk':'mark','heb':'hebrews','1th':'1thessalonians'}
aud=[];newg=0
for k in ['mrk','heb','1th']:
    V=json.load(open(k+'.c.json'));Wb=collections.defaultdict(str)
    for o in json.load(open('web/json/%s.json'%WEBF[k])):
        if 'value' in o and 'verseNumber' in o:Wb[(o['chapterNumber'],o['verseNumber'])]+=o['value']
    ch=collections.OrderedDict();miss=[]
    for v in V:
        e=re.sub(r'\s+',' ',Wb.get((v['c'],v['v']),'')).strip()
        if not e:miss.append((v['c'],v['v']))
        gs=[g for m,g in v['w']]
        for g in gs:
            if g not in G:G[g]=comp(g);newg+=1
        ch.setdefault(str(v['c']),[]).append({'v':v['v'],'t':v['ct'],'w':v['cw'],'g':gs,'e':e,'n':v['n'],'h':v['h'],'he':[HM[h] for h in v['h']]})
        aud.append([audhash(norm(v['ct'])),re.sub(r'[\[\]]','',norm(v['ct'])).strip()])
    json.dump({'id':k,'ch':ch},open(BD+k+'.json','w'),ensure_ascii=False,separators=(',',':'));print(k,len(V),'webmiss',miss,os.path.getsize(BD+k+'.json'))
json.dump(G,open(BD+'gloss-en.json','w'),ensure_ascii=False,separators=(',',':'));print('gloss',len(G),'new',newg)
# --- ЭЗЭН small caps in the first three books + audio
A=json.load(open('/home/claude/mn-kz/audio/texts-mn.json'));rm=set()
for k in ['jhn','1jn','php']:
    d=json.load(open(BD+k+'.json'));n=0
    for c,vs in d['ch'].items():
        for v in vs:
            ch=False
            for i,g in enumerate(v['g']):
                ga=re.sub(r'[^A-Za-zÆØÅæøå]','',g);w=v['w'][i]
                if len(ga)>1 and ga.isupper() and w.upper().startswith('ЭЗЭН') and w!='ЭЗЭН'+w[4:].lower():v['w'][i]='ЭЗЭН'+w[4:].lower();ch=True
            if ch:
                old=v['t'];it=iter(v['w']);v['t']=re.sub(RX,lambda m:next(it),old);n+=1;rm.add(audhash(norm(old)));aud.append([audhash(norm(v['t'])),re.sub(r'[\[\]]','',norm(v['t'])).strip()]);print('  ',k,c,v['v'],v['t'][:80])
    json.dump(d,open(BD+k+'.json','w'),ensure_ascii=False,separators=(',',':'))
A=[x for x in A if x[0] not in rm];have={x[0] for x in A};add=[]
for x in aud:
    if x[0] not in have:have.add(x[0]);add.append(x)
A+=add;json.dump(A,open('/home/claude/mn-kz/audio/texts-mn.json','w'),ensure_ascii=False,separators=(',',':'));print('audio removed',len(rm),'added',len(add),sum(len(x[1]) for x in add),len(A))
