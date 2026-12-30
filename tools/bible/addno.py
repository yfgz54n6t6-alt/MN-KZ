import json,os,re,sys
tot=0
for k in ['jhn','1jn','php','mrk','heb','1th','psa']:
    f='no/%s.txt'%k
    if not os.path.exists(f):continue
    M={}
    for l in open(f).read().strip().split('\n'):
        a,b=l.split('|',1);assert re.match(r'^\d+:\d+$',a),l;assert a not in M,a;M[a]=b.strip()
    p='/home/claude/mn-kz/bible/%s.json'%k;d=json.load(open(p));n=0;miss=[]
    keys=set()
    for c,vs in d['ch'].items():
        for v in vs:
            key='%s:%d'%(c,v['v']);keys.add(key)
            if key in M:v['f']=M[key];n+=1
            else:miss.append(key)
    extra=[x for x in M if x not in keys]
    json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'));print(k,n,'missing',len(miss),miss[:5],'extra',extra[:5]);tot+=n
print(tot)
