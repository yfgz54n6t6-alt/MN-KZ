import pymupdf,json,re,sys,collections
def parse(path):
    d=pymupdf.open(path);L=[];BUL=set()
    for pi,p in enumerate(d):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    t=s['text']
                    if not t.strip():continue
                    if t.strip()=='•':BUL.add((pi,round(s['bbox'][1])));continue
                    x0,y0,x1,y1=s['bbox'];L.append(dict(p=pi,x=(x0+x1)/2,x0=x0,y=round(y0),sz=round(s['size'],1),f=s['font'],t=t))
    L.sort(key=lambda s:(s['p'],s['y'],s['x0']))
    fonts=collections.Counter((s['sz'],s['f']) for s in L);print(fonts.most_common(12),file=sys.stderr)
    verses=[];cur=None;mode=None;heads=[];chap=0;row=[]
    def flush():
        nonlocal row
        row=[]
    for s in L:
        t=s['t'];sz=s['sz'];f=s['f'];bold='Bold' in f;ital='Italic' in f
        m=re.match(r'Kap (\d+), vers (\d+)',t.strip())
        if bold and m:
            cur=dict(c=int(m[1]),v=int(m[2]),t='',w=[],fl='',n=[],h=heads);heads=[];verses.append(cur);mode='text';row=[];continue
        if bold and sz>=11.5:  # headings / chapter titles
            if '— kapittel' in t or t.strip()=='Innhold' or sz>=15:mode='skip';continue
            if mode=='head' and heads and heads[-1]['y']!=s['y'] and heads[-1]['sz']==sz and heads[-1]['p']==s['p'] and s['y']-heads[-1]['y']<20:
                heads[-1]['t']+=' '+t.strip();heads[-1]['y']=s['y']
            else:heads.append(dict(t=t.strip(),sz=sz,y=s['y'],p=s['p']))
            mode='head';continue
        if cur is None:continue
        if ital and sz==11.0 and mode in('text',):
            cur['t']+=(' ' if cur['t'] else '')+t.strip();continue
        if bold and sz==10.0 and t.strip().startswith('Flytende norsk'):mode='fl';continue
        if bold and sz==10.0 and t.strip().startswith('Språknoter'):mode='notes';continue
        if mode in('text','grid') and bold and sz==10.0:
            mode='grid';cur['w'].append(dict(m=t.strip(),g='',x=s['x'],y=s['y'],p=s['p']));continue
        if mode=='grid' and sz==9.0:
            # nearest mn word in the latest row(s) on same page
            cands=[w for w in cur['w'] if w['p']==s['p'] and 0<s['y']-w['y']<40]
            if not cands:print('orphan gloss',cur['c'],cur['v'],t,file=sys.stderr);continue
            ymax=max(w['y'] for w in cands);cands=[w for w in cands if w['y']==ymax]
            w=min(cands,key=lambda w:abs(w['x']-s['x']));w['g']+=(' ' if w['g'] else '')+t.strip();continue
        if mode=='fl':cur['fl']+=(' ' if cur['fl'] else '')+t.strip();continue
        if mode=='notes':
            if s['x0']<50 and not t.startswith(' '):pass
            if cur.get('_ny')!=s['y'] and any((s['p'],s['y']+k) in BUL for k in range(-4,5)):cur['n'].append(t.strip())
            elif cur['n']:cur['n'][-1]+=' '+t.strip()
            else:cur['n'].append(t.strip())
            cur['_ny']=s['y'];continue
        print('unhandled',cur['c'],cur['v'],mode,sz,f,repr(t[:40]),file=sys.stderr)
    for v in verses:
        v['w']=[[w['m'],w['g']] for w in v['w']];v.pop('_ny',None);v['h']=[h['t'] for h in v['h']]
    return verses
if __name__=='__main__':
    for src,k in [('79438bc7-04_Johannes_MSV','jhn'),('10e7e67d-17_1Johannes_MSV','1jn'),('ce44b20a-06_Filipperbrevet_MSV','php')]:
        V=parse('/mnt/user-data/uploads/%s.pdf'%src);json.dump(V,open(k+'.json','w'),ensure_ascii=False)
        print(k,len(V),sum(len(v['w']) for v in V),'emptygloss',sum(1 for v in V for w in v['w'] if not w[1]),'noFl',sum(1 for v in V if not v['fl']),'noText',sum(1 for v in V if not v['t']))
