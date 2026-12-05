import json,re,itertools,sys,collections
CYR='А-Яа-яЁёӨөҮүӘәҒғҚқҢңҰұҺһІі'
def W(s): return set(s.split())
CFG={}
CFG['mn']=dict(
 other=W('юм боловч магадгүй байсан байгаа байх болох'),
 subj=W('би чи та тэр бид тэд'),
 time=W('өчигдөр өнөөдөр маргааш одоо нөгөөдөр уржигдар ноднин саяхан удахгүй түрүүн дараа_нь'),
 fq=W('заримдаа ихэвчлэн дандаа үргэлж байнга хааяа'),
 place=W('энд тэнд гадаа'),
 timemod=W('энэ ирэх өнгөрсөн өнөө'),
 timenoun=W('жил сар өглөө орой өдөр шөнө зун өвөл намар хавар долоо'),
 every=W('бүр болгон'),
 postp=W('дээр доор дотор хажууд ард өмнө дараа хойно хамт цуг тухай талаар төлөө руу рүү луу лүү хүртэл болтол дунд хооронд дагуу турш руугаа рүүгээ луугаа лүүгээ дээрээ хамтдаа'),
 part=W('нь ч л минь чинь маань нар'),
 advg=W('маш их сайн муу хурдан удаан аажуухан тун нэлээд арай жаахан бага зэрэг дахин дахиад бараг бүр их л шууд эрт орой хамгийн зөв буруу үнэхээр ер огт яг сая дөнгөж аль хэдийн хэдийнэ бүгд хамтдаа өөрөө ганцаараа цуг удаа'),
 stop=W('заавал гэж гэсэн гэдэг гэхэд гээд гэв гэнэ ба болон бөгөөд эсвэл буюу харин гэхдээ тэгээд учраас болохоор учир хэрэв хэрвээ бол битгий бүү бас юу хэн хаана хэзээ яагаад ямар хэд хэдэн хэдийд яаж хаашаа хаанаас аль хэний хэнд хэнийг юуг юунд юугаар хэнтэй юутай хэдэд яах яасан хэрхэн тийм үгүй за биш шиг мэт адил зөвхөн ганц иймээс тиймээс'),
 stoptag=W('унд дорд бат батаа болд давид эрдэнэт дорнод галт гэмт гадаад унаад хүчит дуут гэрэлт үнэт чөлөөт эвт өөд хүрээд яриад төлөөд тулд хувьд аврагчид илтгэгчид сонсогчид сурагчид шинжээчид хоньд морьд уучлалт алхангаа зуураа таг тусмаа хүртлээ чинээ үгүйгээ хороо сараа тогломоор долдугаар иймээс тэрнээс үүнд үүнийг үүнээс'),
 verbtag=re.compile(r'(хаар|хээр|хоор|хөөр|саны|сэний|соны|сөний|сны|сний|снээ|сноо|снаа|снөө|сныг|снийг|хаас|хээс|хоос|хөөс|хад|хэд|ход|хөд|санд|сэнд|сонд|сөнд|хыг|хийг|хаа|хээ|хоо|хөө|дгийг|дгаа|жээ|чээ|аад|ээд|оод|өөд|хдаа|хдээ)(аа|ээ|оо|өө)?$'),
 xmod=W('монгол англи орос хятад япон солонгос герман норвеги казах гурван таван арван хорин долоон есөн дөрвөн зургаан найман гучин тавин дөчин жаран далан наян ерэн зуун мянган бүх бусад зарим бүтэн олон цөөн хэдэн шинэ хуучин том жижиг сайхан сайн муу улаан цагаан хар ногоон цэнхэр шар урт богино өндөр намхан халуун хүйтэн дулаан гоё хөөрхөн залуу хөгшин баян ядуу чухал сонин амттай хямд үнэтэй албан гадаад дотоод өөр ийм тийм нөгөө манай танай миний чиний таны түүний бидний тэдний өөрийн'),
 xacc=W('даалгавраа сургуулиа хаалгаа үгээ биеэ хонио энийг бүгдийг тэрийг'),
 xins=W('англиар монголоор оросоор казахаар'),
 xtime=W('гэнэт эхлээд үнэндээ цаашид'),
 humc=W(''),
 hum=W('багш ээж аав ах эгч дүү найз эмч оюутан сурагч хүүхэд хүүхдүүд хүмүүс охин хүү эмээ өвөө нөхөр эхнэр жолооч зочин дарга захирал'),
 nosplit=W('гараг нар нас байр хүн гуай багш эмч авгай хаан хот аймаг сум гол уул нуур гудамж төв хэл улс'),
 cop=re.compile(r'^(бай|бол|биш|алга|бий)'),
 prt=W('билүү уу үү вэ бэ юм шүү дээ даа доо аа ээ оо өө биз байх гэнэ билээ юу юү л ч'),
 aux=re.compile(r'^(бай|бол|өг|ав|үз|чад|эхэл|дуус|яв|ир|оч|гар|ор|суу|орхи|хая|мэд|сур|хүс|дуртай|дургүй|хэрэгтэй|хэрэггүй|ёстой|ёсгүй|алга|бий|биш|үгүй)'),
 mainconv=re.compile(r'(ж|ч|аад|ээд|оод|өөд|х|хаар|хээр|хоор|хөөр|маар|мээр|моор|мөөр|н)$'),
 nounsuf=re.compile(r'^(.+?)(ууд|үүд|нууд|нүүд|чууд|чүүд)$'),
 nounposs=None,
)
CFG['kz']=dict(
 other=W('болса болған екен'),
 subj=W('мен сен сіз ол біз олар сендер сіздер'),
 time=W('кеше бүгін ертең қазір таңертең кешке түнде күндіз биыл былтыр бүрсігүні жақында'),
 fq=W('кейде әдетте әрқашан үнемі жиі сирек'),
 place=W('мұнда онда осында сонда'),
 timemod=W('осы келесі өткен әр'),
 timenoun=W('жылы аптада айда күні жыл апта ай күн'),
 every=W('сайын'),
 postp=W('үшін туралы жайлы арқылы бойынша кейін соң бұрын дейін шейін қарай сайын бойы бірге қоса сияқты секілді'),
 part=W('да де та те ғой ғана'),
 advg=W('өте көп жақсы жаман тез баяу аз сәл қатты әлі тағы қайта енді тым ең дәл тек бірге өзім өзі жай әбден мүлдем ешқашан бәрі бірден ерте кеш дұрыс рет'),
 stop=W('деп деген дейді десе және әрі не немесе бірақ алайда себебі өйткені сондықтан егер онда ал кім қайда қашан неге қалай қандай қанша неше қай қайдан кімнің кімге нені кімді кіммен немен неден қайсы иә жоқ емес бұл мына мынау сол осы анау пен бен мен_ да_ тек'),
 stoptag=W('басты беделді жанды заңды күмәнді қажетті қабатты орынды талантты қабілетті мінезді өнімді мерзімді байды нәтижесінде барына көбіне қойды сәтті етті екенін екіншіден біріншіден үшіншіден ретінде жағдайда кезде кезімде соңында басында арасында ішінде қарағанда байланысты'),
 verbtag=re.compile(r'(ғанда|генде|қанда|кенде|ғанға|генге|ғаннан|геннен|ғанын|генін|қанын|кенін|атынын|етінін|уға|уге|удан|уден|уды|уді|уда|уде|ғанды|генді|ғаны|гені)$'),
 xmod=W('қазақ моңғол орыс ағылшын норвег жаңа ескі үлкен кішкентай жақсы жаман әдемі қызыл ақ қара көк жасыл сары ұзын қысқа биік ыстық суық жылы қымбат арзан маңызды бірінші екінші үшінші төртінші бесінші алтыншы жетінші сегізінші тоғызыншы оныншы туған алғашқы әлеуметтік жеке соңғы жазғы қысқы таңғы кешкі түскі ұзақ барлық кейбір басқа бірнеше көп аз менің сенің оның біздің сіздің олардың өз'),
 xacc=W(''),
 xins=W('қазақша моңғолша ағылшынша орысша'),
 xtime=W('кенет алдымен ақырында'),
 hum=W('анам әкем ағам інім әпкем атам әжем досым балам ұлым қызым балалар ұсақтар адамдар көршім күйеуім әйелім жиенім апам атамыз әжеміз'),
 humc=W('мұғалім дәрігер оқушы студент бала қонақ бағшы дарғы'),
 nosplit=W('ханым мырза аға апа'),
 cop=re.compile(r'^(бар|жоқ|емес|еді|екен|керек|қажет|бол)'),
 prt=W('ма ме ба бе па пе ғой екен шығар ғана да де'),
 aux=re.compile(r'^(жатыр|жүр|отыр|тұр|бол|ал|бер|кет|қал|көр|шық|шығ|кел|қой|сал|таста|жібер|керек|қажет|мүмкін|тиіс|бар|жоқ|еді|едім|едік|екен|емес|баста|біл|ұнайды|ұнамайды)'),
 mainconv=re.compile(r'(ып|іп|п|а|е|й|у|ғы|гі|қы|кі|ғысы|гісі|қысы|кісі|ғым|гім|қым|кім)$'),
 nounsuf=re.compile(r'^(.+?)(лар|лер|дар|дер|тар|тер)$'),
 nounposs=re.compile(r'^(.+?)(ымыз|іміз|ыңыз|іңіз|мыз|міз|ңыз|ңіз|ым|ім|ың|ің|сы|сі|м|ң|ы|і)$'),
)
XN={'mn':set(),'kz':set()}
import os
for _l in XN:
    _f='/home/claude/work/xn_%s.txt'%_l
    if os.path.exists(_f): XN[_l]=set(open(_f,encoding='utf-8').read().split())
PLACES=W('монгол улаанбаатар ховд дархан эрдэнэт баян-өлгий өлгий норвеги америк хятад орос япон солонгос говь архангай увс хөвсгөл осло бээжин сөүл москва герман англи франц қазақстан алматы астана моңғолия норвегия ресей қытай еуропа ази африк')
ABLADJ={'mn':W('дүү ах илүү дутуу өөр дээр хойш өмнө гадна эхлэн болж хамаарч шалтгаалж айдаг айж их бага том өндөр хурдан сайн муу'),'kz':W('артық кем басқа бұрын кейін бері бастап гөрі үлкен кіші жақсы жаман биік тез көп аз жылырақ')}
def analyse(lang,x,pos,N):
    cf=CFG[lang];c=x['c'];cs=x['cs'];n=len(c)
    if n<3 or n>9: return None,'len'
    if any(re.search(r'[,;:«»“”"()—–.!?…]',w) for w in c[:-1]) or any(not re.search('['+CYR+']',w) for w in c): return None,'punct'
    low=[w.lower() for w in c]
    if any(w in cf['stop'] for w in low): return None,'stopword'
    WH={'mn':r'^(хэд\w*|юу\w*|юун\w*|хэн\w*|ямар|хаана\w*|хаашаа|хэзээ\w*|яагаад|яаж|яах\w*|яасан|аль|хичнээн)$','kz':r'^(не|нені|неге|неден|немен|несі|кім\w*|қайда\w*|қашан\w*|қалай|қандай|қанша\w*|неше\w*|қай|қайсы\w*)$'}[lang]
    if any(re.match(WH,re.sub(r'[.!?]','',w)) for w in low): return None,'wh'
    if lang=='kz':
        # «мен» must be the pronoun: only at index 0/1 with a 1sg verb, never after a bare noun (= and)
        for i,w in enumerate(low):
            if w=='мен' and not (i<=2 and re.search(r'(мын|мін|бын|бін|пын|пін|дым|дім|тым|тім|ймын|ймін|сам|сем|мақпын|мекпін|бақпын|бекпін|йын|йін)$',re.sub(r'[.!?]','',low[-1]))): return None,'men'
    def noun(w,raw):
        if raw[:1].isupper() and raw.lower()!=raw: return True
        if pos.get(w)=='n': return True
        m=cf['nounsuf'].match(w)
        if m and pos.get(m.group(1))=='n': return True
        if cf['nounposs'] is not None:
            m=cf['nounposs'].match(w)
            if m and len(m.group(1))>=2 and pos.get(m.group(1))=='n': return True
        return False
    def cls(i):
        w=low[i];t=cs[i]
        if t!='-':
            t0=t.rstrip('*')
            if w in cf['stoptag'] or cf['verbtag'].search(w): return 'STOP'
            if t0=='gen': return 'GEN'
            if t0=='post': return 'POSTP'
            if c[i][:1].isupper() and i>0 and lang=='mn' and t0=='dat' and not re.search(r'(нд|д|т)$',w): return 'NOUN'
            if t0=='com' and lang=='mn' and not re.search(r'(гаа|гээ|гоо|гөө)$',w) and i+1<n and (cs[i+1]!='-' or pos.get(low[i+1]) in('n','a')) and low[i+1] not in cf['subj']: return 'MOD'
            return 'C:'+t0
        if w in cf.get('other',()): return 'OTHER'
        if lang=='kz' and (re.search(r'(ушы|уші)(лар|лер)?$',w) or (len(w)>=3 and w.endswith('у') and t=='-' and w not in('су','ту','бу','қару','жау','тау','бау'))): return 'STOP' if re.search(r'(ушы|уші)',w) else 'OTHER'
        if lang=='mn' and re.search(r'гч(ид)?$',w) and len(w)>5: return 'STOP'
        if w in cf['xacc'] or (lang=='mn' and re.search(r'(ийгээ|ыгаа|ыгоо|ийгөө)$',w)): return 'C:acc'
        if w in cf['xins']: return 'MOD' if (lang=='kz' and i+1<n-1 and (cs[i+1]!='-' or pos.get(low[i+1])=='n' or low[i+1] in XN[lang])) or (lang=='kz' and i+1==n-1 and False) else 'C:ins'
        if w in cf['xtime']: return 'T'
        if w in cf['xmod']: return 'MOD'
        if w in XN[lang]: return 'NOUN'
        if w in cf['subj']: return 'S'
        if w in cf['time']: return 'T'
        if w in cf['fq']: return 'T'
        if w in cf['place']: return 'L'
        if w in cf['postp']: return 'POSTP'
        if w in cf['part']: return 'PART'
        if w in cf['every']: return 'EVERY'
        if w in cf['advg']: return 'ADVG'
        if w in cf['timemod']: return 'TMOD'
        p=pos.get(w)
        if p in('a','num') or re.fullmatch(r'\d+',w): return 'MOD'
        if noun(w,c[i]): return 'NOUN'
        return 'OTHER'
    K=[cls(i) for i in range(n)]
    for i in range(n-2):
        if K[i]=='OTHER' and K[i+1]=='POSTP' and low[i] not in cf.get('other',()) and not cf['verbtag'].search(low[i]) and not re.search(r'(сан|сэн|сон|сөн|х|ж|ч|ған|ген|қан|кен|у)$',low[i]): K[i]='NOUN'
    SP={'mn':W('нар хоёр гурав дөрөв хоёулаа гурвуулаа бүгд бүгдээрээ өөрөө өөрсдөө'),'kz':W('екеуміз үшеуміз бәріміз өзім өзің өзі өзіміз екеуі бәрі')}[lang]
    for i in range(n-1):
        if K[i]=='S' and re.match(r'^нар(т|ыг|тай|аас|ын|аар)',low[i+1]): K[i]='MOD'
        elif K[i]=='S' and low[i+1] in SP: K[i+1]='PART'
    for i in range(n-1):
        nx=i+1
        while nx<n-1 and K[nx]=='PART': nx+=1
        if K[i]=='C:abl' and (pos.get(low[nx])=='a' or low[nx] in ABLADJ[lang] or low[nx] in cf['xmod']): return None,'abl-comp'
        if K[i]=='C:abl' and (pos.get(low[i+1])=='a' or low[i+1] in ABLADJ[lang] or low[i+1] in cf['xmod']): return None,'abl-comp'
    # тэр/ол as demonstrative: followed by a bare noun/modifier -> modifier
    for i in range(n-1):
        if K[i]=='S' and low[i] in('тэр','ол','та') and K[i+1] in('NOUN','MOD') and i+1<n-1 and low[i]!='та': K[i]='MOD'
    en=x['en'].strip().lstrip('“"(')
    for i in range(n-1):
        if K[i]=='TMOD' and low[i] in('ирэх','өнгөрсөн','келесі','өткен') and low[i+1] not in cf['timenoun'] and not re.search(r'^(жил|сар|долоо|апта|ай|жыл)',low[i+1]): return None,'tmod'
        if K[i]=='C:abl' and any(low[j] in('дейін','шейін','хүртэл','болтол') for j in range(i+1,min(n,i+4))): return None,'from-to'
    for i in range(n):
        if K[i]=='S' and low[i] in('тэр','ол','тэд','олар') and not re.match(r'(He|She|They|It)\b',en): return None,'ter'
    if lang=='kz':
        for i in range(n-1):
            if K[i]=='POSTP' and cs[i]=='post' and not re.search(r'(нда|нде|на|не|нан|нен)$',low[i]): return None,'post-bare'
            if K[i]=='C:acc' and i>0 and (pos.get(low[i-1])=='num' or re.fullmatch(r'\d+',low[i-1])) and re.search(r'(ты|ті|ды|ді)$',low[i]): return None,'num-adj'
            if K[i]=='C:abl' and K[i+1]=='C:dat' and low[i][:4]==low[i+1][:4]: return None,'abl-dat'
            if re.search(r'(ған|ген|қан|кен)(ы|і|ым|ім|ың|ің|ыңыз|іңіз|ымыз|іміз)?(ға|ге|нан|нен|да|де|ды|ді|н)?$',low[i]) and len(low[i])>5 and K[i]!='OTHER': return None,'kzverb'
    def isname(j): return c[j][:1].isupper() and c[j].lower()!=c[j] and (j>0 or lang=='mn') and low[j] not in PLACES and low[j] not in cf['subj'] and low[j] not in cf['time']
    chunks=[];run=[];i=0;why=None
    def closeB():
        nonlocal run
        if not run: return True
        if K[run[-1]]!='NOUN': return False
        chunks.append((run,'B'));run=[];return True
    while i<n-1:
        k=K[i]
        if k=='STOP': return None,'stoptag'
        if k in('OTHER','ADVG'): break
        if k in('GEN','MOD','TMOD','NOUN'):
            # unknown-looking word directly before a postposition is fine (ширээн дээр)
            run.append(i)
            # time phrase: (энэ|ирэх…) + time noun
            if k=='NOUN' and len(run)>=2 and K[run[-2]]=='TMOD' and low[i] in cf['timenoun'] and len(run)==2:
                chunks.append((run,'T'));run=[]
        elif k=='EVERY':
            if run and low[run[-1]] in cf['timenoun'] or (run and K[run[-1]]=='NOUN'): run.append(i);chunks.append((run,'T'));run=[]
            else: return None,'every'
        elif k.startswith('C:'):
            if run and K[run[-1]]=='NOUN' and all(K[q] in('GEN','MOD') for q in run[:-1]) and (isname(run[-1]) or low[run[-1]] in cf['hum'] or (low[run[-1]] in cf['humc'] and cs[i].endswith('*'))) and (cs[i].endswith('*') or not any(low[i].startswith(h[:3]) for h in (cf['hum']|cf['nosplit']))) and not (c[i][:1].isupper()):
                chunks.append((run,'B'));run=[]
            chunks.append((run+[i],k[2:]));run=[]
        elif k=='S':
            if run: return None,'run-before-pron'
            chunks.append(([i],'S'))
        elif k in('T','L'):
            if not closeB(): return None,'run-before-T'
            chunks.append(([i],'T' if k=='T' else 'loc'))
        elif k=='POSTP':
            if run: chunks.append((run+[i],'pp'));run=[]
            elif chunks and chunks[-1][1] not in('S','T'): chunks[-1]=(chunks[-1][0]+[i],'pp')
            else: return None,'postp'
        elif k=='PART':
            if run:
                run.append(i)
                if not (K[run[-2]]=='NOUN'): return None,'part'
                chunks.append((run,'B'));run=[]
            elif chunks: chunks[-1]=(chunks[-1][0]+[i],chunks[-1][1])
            else: return None,'part0'
        i+=1
    tail=run+list(range(i,n)) if run else list(range(i,n))
    if run and tail[0]!=run[0]: return None,'x'
    # unknown word right before a postposition: retry not supported -> conservative
    # split a human/name subject off the front of the tail: «Өчигдөр Болд ном уншсан»
    if run:
        h=None
        for a,j in enumerate(run):
            if K[j]=='NOUN' and (isname(j) or low[j] in cf['hum']) and all(K[q] in('GEN','MOD') for q in run[:a]):
                h=a;break
            if K[j] not in('GEN','MOD'): break
        if h is not None and h+1<len(tail) and low[tail[h+1]] not in cf['nosplit'] and not (isname(run[h]) and isname(tail[h+1]) if tail[h+1]<n-1 else False):
            nm=isname(run[h]);nxt=tail[h+1]
            if nm and nxt==n-1 and K[nxt]=='NOUN': pass
            elif (nm and not (lang=='kz' and re.search(r'(ы|і)$',low[nxt]) and K[nxt]=='NOUN')) or (not nm and K[nxt] in('MOD','ADVG','OTHER') and nxt<n-1) or (not nm and nxt==n-1 and False):
                chunks.append((run[:h+1],'B'));tail=tail[h+1:]
    # tail check: [pre*] main aux* particle*
    t=tail[:];
    j=len(t)-1;peeled=0
    while j>0 and re.sub(r'[.!?]','',low[t[j]]) in cf['prt'] and peeled<2: j-=1;peeled+=1
    a=0
    while j>0 and cf['aux'].match(low[t[j]]) and a<2 and cf['mainconv'].search(low[t[j-1]]): j-=1;a+=1
    # t[j] is the main predicate; if aux were peeled it should look like a converb/infinitive or be a noun/adjective predicate
    pre=t[:j]
    for q in t[:-1]:
        if cf['verbtag'].search(low[q]): return None,'tailverb'
    core=[re.sub(r'[.!?]','',low[q]) for q in t if re.sub(r'[.!?]','',low[q]) not in cf['prt']]
    COP=cf['cop']
    if (not core or (len(core)==1 and COP.match(core[0]))) and chunks:
        last=chunks[-1]
        if last[0][-1]==t[0]-1 and (not core or last[1] not in ('dat','loc','pp')):
            chunks=chunks[:-1]
    for q in pre:
        if K[q] not in('NOUN','MOD','ADVG','GEN','TMOD'): return None,'tail:'+low[q]
    types=[k for _,k in chunks]
    if sum(1 for k in types if k in('S','B'))>1: return None,'two-subj'
    if len(chunks)<2: return None,'few'
    if len(chunks)>4: return None,'many'
    return (chunks,tail,K),None
def perms(chunks,attr=(),nominal=(),tailnom=False):
    m=len(chunks);types=[k for _,k in chunks];out=[]
    for p in itertools.permutations(range(m)):
        if p==tuple(range(m)): continue
        ok=True
        # time chunks keep their relative order
        tp=[q for q in p if types[q]=='T']
        if tp!=sorted(tp): ok=False
        for posn,q in enumerate(p):
            if types[q] in('S','B'):
                before=[types[r] for r in p[:posn]]
                if posn>=2 and not(posn==2 and all(b in('T','loc','dat','pp') for b in before)): ok=False
                if posn>=3: ok=False
        for posn,q in enumerate(p):
            if q in attr:
                nxt=p[posn+1] if posn+1<m else None
                if (nxt is None and tailnom) or (nxt is not None and nxt in nominal): ok=False
        if ok: out.append(p)
    return out
def run(lang):
    d=json.load(open('/home/claude/work/corpus_%s.json'%lang));P=json.load(open('/home/claude/work/pos_%s.json'%lang))
    pos=P['pos'];N=set(P['N']);res=[];why=collections.Counter()
    for x in d:
        r,w=analyse(lang,x,pos,N)
        if not r: why[w.split(':')[0]]+=1;continue
        chunks,tail,K=r;c=x['c'];alts=[]
        low=[w.lower() for w in c]
        attr=set(q for q,(ix,k) in enumerate(chunks) if lang=='mn' and k=='com' and not re.search(r'(гаа|гээ|гоо|гөө|нь)$',low[ix[-1]]))
        nominal=set(q for q,(ix,k) in enumerate(chunks) if k not in('S','T','loc'))
        tailnom=K[tail[0]] in('NOUN','MOD','GEN','TMOD') and len(tail)>1
        orig_bad=False
        for p in perms(chunks,attr,nominal,tailnom):
            order=[i for q in p for i in chunks[q][0]]+tail
            if sorted(order)!=list(range(len(c))): alts=None;break
            s=' '.join(c[i] for i in order)
            if s not in x['a'] and s!=' '.join(c): alts.append((order,s))
        if alts: res.append(dict(s=x['s'],en=x['en'],c=c,ch=[(' '.join(c[i] for i in ix),k) for ix,k in chunks],tail=' '.join(c[i] for i in tail),alts=alts))
    return res,why,len(d)
if __name__=='__main__':
    import random
    for lang in sys.argv[1].split(','):
        res,why,n=run(lang);json.dump(res,open('/home/claude/work/alts_%s.json'%lang,'w'),ensure_ascii=False)
        print(lang,'sentences',n,'with new alternates',len(res),'alternates',sum(len(r['alts']) for r in res));print(' skipped:',dict(why.most_common(14)))
        random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
        for r in random.sample(res,min(int(sys.argv[3]) if len(sys.argv)>3 else 40,len(res))):
            print('  ',' '.join(f'[{a}]{k}' for a,k in r['ch']),'|',r['tail'],'  ⇒ ',' / '.join(s for _,s in r['alts'][:3]),('…+%d'%(len(r['alts'])-3) if len(r['alts'])>3 else ''))
