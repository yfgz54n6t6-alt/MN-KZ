import json,re,math
RX=r"[А-ЯЁӨҮа-яёөүA-Za-z0-9]+(?:-[А-ЯЁӨҮа-яёөү]+)?"
PG={('heb',1,9):"Бурхан, таны Бурхан таныг баяр баяслын тосоор тосолж Нөхдийн тань дээр таныг томилжээ",('heb',1,11):"Та харин оршсоор байна. Тэдгээр нь бүгд дээл хувцас адил элэгдэнэ.",('heb',1,12):"Тэд хувцас мэт солигдоно. Зөвхөн Та л хэвээр оршино. Жилүүд тань хэзээ ч төгсөшгүй” гэжээ.",('heb',2,7):"Алдар нэр, сүр жавхланг тэдэнд титэмлэжээ.",('heb',2,8):"гэсэн байдаг. Ийнхүү алив бүхнийг хүмүүнд захируулсан учраас Тэрбээр хүмүүнд үл захирагдах юуг ч үлдээгээгүй аж. Гэвч алив бүхэн хүмүүнд захирагдсаныг эдүгээ хүртэл биелэгдсэнийг бид хараахан хараагүй л байна.",('heb',3,8):"Оюун бодолдоо бүү муйхарла.",('heb',3,9):"Үйлсийг минь дөчин жил харсан атлаа Намайг сорьсон.",('heb',3,10):"«Энэ ард түмний бодол сэтгэл нь төөрөлдөж, Миний арга замуудыг ер ухаардаггүй.",('heb',3,11):"Тэд амралт руу минь орохгүй» гэж хэлсэн” гэсэн байдаг.",('heb',8,9):"Гараас нь зууран дагуулахдаа байгуулсан гэрээтэй адилгүй. Тэд Миний гэрээг баримтлаагүй учир Би ч тэднийг хайхраагүй юм. ЭЗЭН Би тунхаглаж байна.",('heb',8,10):"ЭЗЭН Би тунхаглаж байна. Би хууль заавраа сэтгэл зүрхэнд нь шингээж, Оюун бодолд нь бичнэ. Би тэдний Бурхан, тэд Миний ард түмэн болно.",('heb',8,11):"Хүн бүр бусдадаа, эсвэл ахан дүүстээ «ЭЗЭНийг таньж мэд» гэж хэлэхгүй.",('heb',8,12):"Тэдний хилэнц нүглийг Би дахиж дурсахгүй” гэжээ.",('heb',10,7):"Хуйлмал номд Миний тухай бичигдсэн ёсоор Хүсэл тааллыг тань гүйцээхээр Би ирлээ, Бурхан минь!» гэлээ” хэмээн хэлжээ.",('heb',10,16):"ЭЗЭН Би тунхаглаж байна. Би хууль заавраа сэтгэл зүрхэнд нь шингээж, Оюун бодолд нь бичнэ.",('heb',10,17):"Би дахиж дурсахгүй” гэсэн байдаг.",('heb',10,37):"Айсуй Тэрбээр ирнэ, үл саатна.",('heb',10,38):"Хэрэв тэрээр ухрах аваас Сэтгэл минь түүнийг үл таална” гэсэн байдаг.",('heb',12,6):"Хүлээж авсан хүүгээ Тэрбээр зэмлэдэг” гэсэн байдаг.",('mrk',1,3):"ЭЗЭНий замыг бэлтгэцгээ. Түүний их замыг тэгшилцгээ» гэнэ” хэмээн бичигдсэн ёсоор,",('mrk',7,7):"Харин Надад хий хоосон мөргөдөг” гэсэн байдаг.",('mrk',9,45):"Хэрэв хөл чинь чамайг гэм нүгэлд унагавал тас цавчиж хая. Тамд хоёр хөлтэйгөө хаягдсанаас чи амь руу хөлгүйгээр орох нь дээр.",('mrk',12,11):"Энэ нь бидэнд ямар гайхалтай харагдана вэ!» гэсэн байдаг!” гэлээ.",('mrk',13,25):"Тэнгэрийн эрхэс сэгсрэгдэнэ”."}
BAD=json.load(open('bad2.json'))
def capw(m,c):
    if c==2:return m
    return m[0]+m[1:].lower() if c==1 else m.lower()
def heur(v):
    # sentence starts + capitalised glosses
    toks=list(re.finditer(RX,v['t']));d=[]
    for i,(mt,(m,g)) in enumerate(zip(toks,v['w'])):
        before=v['t'][:mt.start()].rstrip();start=(i==0) or re.search(r'[.!?][”»“"\]\)]*$',before) is not None or (before.endswith('/') )
        gl=re.sub(r'^\(?','',g);gcap=gl[:1].isupper() and not g.startswith('(')
        gall=re.sub(r'[^A-Za-zÆØÅæøå]','',g);allc=len(gall)>1 and gall.isupper()
        d.append(2 if allc else (1 if (start or gcap) else 0))
    return d
out={}
for k in ['mrk','heb','1th']:
    V=json.load(open(k+'.json'));parts=''.join(l[5:] for l in open('case2_%s.txt'%k).read().strip().split('\n')).split('.')
    assert len(parts)==len(V);nb=0
    for v,s in zip(V,parts):
        n=len(v['w']);key='%d:%d'%(v['c'],v['v'])
        if key in BAD[k] or len(s)!=math.ceil(n/3):
            nb+=1;d=heur(v);pg=PG.get((k,v['c'],v['v']))
            if pg:
                pt=re.findall(RX,pg);up=[x.upper() for x in pt];mine=[w[0] for w in v['w']];pos=None
                for st in range(len(mine)-len(up),-1,-1):
                    if mine[st:st+len(up)]==up:pos=st;break
                if pos is None:print('  no align',k,key)
                else:
                    for j,x in enumerate(pt):d[pos+j]=2 if (x.isupper() and len(x)>1) else (1 if x[0].isupper() else 0)
                    if pos>0 and pos+0<len(d) and False:pass
            if key not in BAD[k]:print('  len mismatch',k,key)
        else:
            d=[]
            for ch in s:
                x=26 if ch=='_' else ord(ch)-97;d+=[x//9,(x//3)%3,x%3]
            d=d[:n]
        ws=[capw(m,c) for (m,g),c in zip(v['w'],d)]
        # ЭЗЭН small-caps forms
        for i,(m,g) in enumerate(v['w']):
            gall=re.sub(r'[^A-Za-zÆØÅæøå]','',g)
            if len(gall)>1 and gall.isupper() and m.startswith('ЭЗЭН'):ws[i]='ЭЗЭН'+m[4:].lower()
        v['cw']=ws;it=iter(ws);v['ct']=re.sub(RX,lambda m:next(it),v['t']).replace(' / ',' ')
    json.dump(V,open(k+'.c.json','w'),ensure_ascii=False);print(k,'fallback verses',nb)
    for v in V:
        if '%d:%d'%(v['c'],v['v']) in BAD[k]:print('  ',v['c'],v['v'],v['ct'][:170])
