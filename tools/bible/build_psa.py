import json,re,collections,os
exec(open('build2.py').read().split('# --- headings')[0])
P4=dict(zip(json.load(open('parts4_order.json')),[x for l in open('en4.txt').read().strip().split('\n') for x in l.split('¦')]))
PM.update({k:v for k,v in P4.items() if k not in PM})
HE={1:'Book One (1–41). God’s word gives joy',8:'The worth of man. For the choir director: on the gittith. A psalm of David',
22:'Forsaken by God, but then saved. The prayer Jesus prayed when he suffered. For the choir director: to the tune “Ayeleth Hashahar”. A psalm of David',
23:'Yahweh is the good shepherd. A psalm of David',24:'The King of glory. A psalm of David',25:'A life according to God’s true word. Acrostic poem. A song of David',
46:'God is our defence. For the choir director: according to “Alamoth”. A song of the sons of Korah',
51:'Renewal from God’s Spirit. The fourth penitential psalm. For the choir director. A psalm of David, when the prophet Nathan came to him after he had been with Bathsheba',
67:'Praise God, all peoples! For the choir director: with stringed instruments. A psalm, a song',100:'A call to give thanks. A psalm of thanksgiving',
103:'Young as the eagle. A song of David',110:'Priest and king. A psalm of David',121:'God watches over Israel. A song for the pilgrim journeys.',
130:'Prayer from the depths of the heart. The sixth penitential psalm. A song for the pilgrim journeys.',138:'Thanks for God’s promise. By David.',139:'God knows me. For the choir director. A psalm of David'}
at=lambda t:re.sub(r'([^.,!?:;”»"]) / ',r'\1, ',t).replace(' / ',' ')
NF=json.load(open('notes_fix.json'))
V=json.load(open('psa.c.json'));Wb=collections.defaultdict(str)
FX=dict(l.split('=',1) for l in open('en_psa_fix.txt').read().strip().split('\n'))
for v in V:
    for w in v['w']:
        if v['c']==1 and v['v']==3 and w[1]=='tre':w[1]='et-tre'
        if v['c']==1 and v['v']==1 and w[1]=='hvor':w[1]='hvor-(svært)'
_comp=comp
def comp(g):
    if g in FX:return FX[g]
    e=_comp(g)
    if '-da' in g:e=e.replace('-then','-please')
    e=e.replace('(you)','(you-all)') if '(dere)' in g else e
    return re.sub(r'^(they|them)-who-','those-who-',e)
G['ved-siden-av']='beside'
for o in json.load(open('web/json/psalms.json')):
    if 'value' in o and 'verseNumber' in o:Wb[(o['chapterNumber'],o['verseNumber'])]+=o['value']+' '
ch=collections.OrderedDict();aud=[];newg=0;miss=[]
for v in V:
    e=re.sub(r'\s+',' ',Wb.get((v['c'],v['v']),'')).strip()
    if not e:miss.append((v['c'],v['v']))
    gs=[g for m,g in v['w']]
    for g in gs:
        if g not in G:G[g]=comp(g);newg+=1
    ch.setdefault(str(v['c']),[]).append({'v':v['v'],'t':v['ct'],'w':v['cw'],'g':gs,'e':e,'n':NF['psa']['%d:%d'%(v['c'],v['v'])],'h':v['h'],'he':[HE[v['c']]] if v['h'] else []})
    a=at(v['ct']);aud.append([audhash(norm(a)),re.sub(r'[\[\]]','',norm(a)).strip()])
json.dump({'id':'psa','ch':ch},open(BD+'psa.json','w'),ensure_ascii=False,separators=(',',':'));print('psa',len(V),'webmiss',miss,os.path.getsize(BD+'psa.json'))
json.dump(G,open(BD+'gloss-en.json','w'),ensure_ascii=False,separators=(',',':'));print('gloss',len(G),'new',newg)
for k in ['jhn','1jn','php','mrk','heb','1th']:
    d=json.load(open(BD+k+'.json'));n=0
    for c,vs in d['ch'].items():
        for v in vs:
            nn=NF[k]['%s:%d'%(c,v['v'])]
            if nn!=v['n']:
                assert ''.join(nn).replace(' ','')==''.join(v['n']).replace(' ',''),(k,c,v['v']);v['n']=nn;n+=1
    json.dump(d,open(BD+k+'.json','w'),ensure_ascii=False,separators=(',',':'));print(k,'notes merged in',n,'verses')
A=json.load(open('/home/claude/mn-kz/audio/texts-mn.json'));have={x[0] for x in A};add=[]
for x in aud:
    if x[0] not in have:have.add(x[0]);add.append(x)
A+=add;json.dump(A,open('/home/claude/mn-kz/audio/texts-mn.json','w'),ensure_ascii=False,separators=(',',':'));print('audio added',len(add),sum(len(x[1]) for x in add),len(A))
print(add[0],add[30])
print([ (g,G[g]) for g in list(dict.fromkeys(g for v in V[:12] for m,g in v['w']))[:40]])
print(ch['51'][0]['e'],'|',ch['22'][30]['e'],'|',ch['139'][23]['e'])
print([len(ch[c]) for c in ch])
