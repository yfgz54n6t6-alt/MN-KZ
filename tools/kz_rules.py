import json,re
d=json.load(open('/home/claude/work/corpus_kz.json'))
DATP=re.compile(r'^(маған|саған|сізге|оған|бізге|сендерге|сіздерге|оларға|балаларға|балаға|анама|әкеме|досыма|қонақтарға)$')
EXPV=re.compile(r'^(ұна|ұнама|көрін|қызық|жақсы көрін|ұнай)')
CLAUSE=re.compile(r'(ғанын|генін|қанын|кенін|ғанымды|генімді|қанымды|кенімді|ғаныңды|геніңді|атынын|етінін|йтынын|йтінін|атынымды|етінімды|етінімді|йтынымды|йтінімді|ғандарын|гендерін|ғанымызды|геніміз|етінін|атынын|уын|уін|ғанына|геніне)$')
cands=[]
def key(c):return ' '.join(c)
for x in d:
    c=x['c'];L=len(c)
    if L<3 or L>9:continue
    acc=set(x['a'])|{key(c)}
    out=[]
    # R1 dative experiencer with ұнау/көріну
    if any(EXPV.match(w) for w in c[-2:]):
        for i,w in enumerate(c):
            if DATP.match(w) and i>0:
                out.append(('R1',[c[i]]+c[:i]+c[i+1:]))
    # R2 атынан/орнына/үшін phrase moves past next element before verb
    for i,w in enumerate(c):
        if w in ('атынан','орнына','атымнан','атымыздан') and i>=1 and i<L-2:
            st=i-1 if c[i-1].endswith(('ның','нің','дың','дің','тың','тің','ым','ім','м')) else i
            ph=c[st:i+1];rest=c[i+1:L-1]
            if 1<=len(rest)<=2:
                out.append(('R2',c[:st]+rest+ph+[c[-1]]))
    # R5 object clause: subject pronoun first, clause ends with CLAUSE, then verb(s)
    if c[0] in ('мен','ол','біз','сен','сіз','олар'):
        for i in range(1,L-1):
            if CLAUSE.search(c[i]) and i>=2:
                out.append(('R5',c[1:i+1]+[c[0]]+c[i+1:]))
                break
    # R6 dative pronoun after clause -> before clause
    for i in range(1,L-1):
        if CLAUSE.search(c[i]) and i+1<L-1 and DATP.match(c[i+1]):
            # find clause start: after subject (index1) 
            s0=1 if c[0] in ('мен','ол','біз','сен','сіз','олар') else 0
            out.append(('R6',c[:s0]+[c[i+1]]+c[s0:i+1]+c[i+2:]))
    # R7 quote ... деп + subject pronoun after quote -> subject first
    for i,w in enumerate(c):
        if w=='деп' and i+1<L and c[i+1] in ('мен','ол','біз','сен','сіз','олар'):
            out.append(('R7',[c[i+1]]+c[:i+1]+c[i+2:]))
    for r,o in out:
        if key(o) not in acc and o!=c:
            cands.append((r,x['s'],key(o)))
seen=set()
for r,s,o in cands:
    if (s,o) in seen:continue
    seen.add((s,o));print(r,'|',s,'|',o)
print(len(seen))
