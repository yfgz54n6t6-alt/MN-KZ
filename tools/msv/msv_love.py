import json
V=[
("John 3:16 – Иохан 3:16","Бурхан хүн төрөлхтнийг ийнхүү хайрласан учир цорын ганц Хүүгээ өгсөн юм. Ингэснээр Хүүд итгэдэг бүхэн мөхөхгүй, харин мөнх амьтай болно.","God loved humankind so much that he gave his one and only Son. In this way everyone who believes in the Son will not perish, but will have eternal life.",
 [["Бурхан","God"],["хүн төрөлхтнийг","humankind (object)"],["ийнхүү","in this way, so much"],["хайрласан","loved"],["учир","because, so"],["цорын ганц","one and only"],["Хүүгээ","his Son (-ээ: his own)"],["өгсөн юм","gave (юм: it is so)"],["Ингэснээр","in this way, by doing so"],["Хүүд итгэдэг","who believes in the Son (итгэх + -д)"],["бүхэн","everyone, all"],["мөхөхгүй","will not perish"],["харин","but, instead"],["мөнх амьтай","with eternal life (-тай: having)"],["болно","will become"]],
 "💡 «-тай болох» = to come to have: мөнх амьтай болно = will have eternal life. «хайрласан учир» = because (he) loved – the reason comes first."),
("1 John 4:8 – 1 Иохан 4:8","Харин бусдыг хайрладаггүй хүн Бурханыг мэддэггүй, яагаад гэвэл Бурхан бол хайр юм.","But the person who does not love others does not know God, because God is love.",
 [["Харин","but"],["бусдыг","others (object)"],["хайрладаггүй хүн","a person who does not love (-даггүй: never does)"],["Бурханыг","God (object)"],["мэддэггүй","does not know"],["яагаад гэвэл","because (lit. if you ask why)"],["Бурхан бол хайр","God is love (X бол Y = X is Y)"],["юм","(it) is – sentence ending"]],
 "💡 «X бол Y (юм)» = X is Y. «-даггүй хүн» = a person who does not …: the describing words come before хүн."),
("1 John 4:19 – 1 Иохан 4:19","Бурхан эхлээд биднийг хайрласан тул бид хайрладаг.","We love because God first loved us.",
 [["Бурхан","God"],["эхлээд","first"],["биднийг","us"],["хайрласан","loved"],["тул","because, since (after the reason)"],["бид","we"],["хайрладаг","love (habit, always)"]],
 "💡 «тул» comes after the reason: «хайрласан тул» = because (he) loved. Mongolian: reason first, result last."),
("Romans 5:8 – Ром 5:8","Гэтэл биднийг гэм нүгэлтэн хэвээрээ байхад Христ бидний төлөө үхсэн. Үүгээр биднийг гэх хайр энэрлээ Бурхан харуулсан билээ.","But while we were still sinners, Christ died for us. By this God showed his love for us.",
 [["Гэтэл","but"],["биднийг","us"],["гэм нүгэлтэн","sinner (гэм нүгэл = sin)"],["хэвээрээ","still, unchanged"],["байхад","while (we) were (-хад: when, while)"],["Христ","Christ"],["бидний төлөө","for us"],["үхсэн","died"],["Үүгээр","by this"],["биднийг гэх","for us (lit. that says “us”)"],["хайр энэрлээ","his love and mercy (-ээ: his own)"],["харуулсан","showed"],["билээ","(you see) – a solemn ending"]],
 "💡 «бидний төлөө» = for us. «-хад⁴» = while/when: гэм нүгэлтэн хэвээрээ байхад = while (we) were still sinners."),
("Romans 6:23 – Ром 6:23","Учир нь гэвэл, гэм нүглийн хөлс төлбөр нь үхэл, харин Бурханы үнэгүй бэлэг нь бидний Эзэн Христ Есүстэй нэгдмэл мөнх амь билээ.","For the wages of sin is death, but the free gift of God is eternal life in union with Christ Jesus our Lord.",
 [["Учир нь гэвэл","for, because"],["гэм нүглийн","of sin"],["хөлс төлбөр","wages, payment"],["нь","(marks the topic: “as for …”)"],["үхэл","death"],["харин","but"],["Бурханы","God’s"],["үнэгүй бэлэг","free gift (үнэгүй = without price)"],["бидний Эзэн","our Lord"],["Христ Есүстэй нэгдмэл","united with Christ Jesus (-тэй: with)"],["мөнх амь","eternal life"],["билээ","(you see) – a solemn ending"]],
 "💡 «X нь Y» = X is Y: here «нь» marks the topic instead of «бол». Two such sentences are joined by «харин» (but)."),
("Ephesians 2:8 – Ефес 2:8","Тэгэхлээр та нар итгэлээр дамжин хайр ивээлээр аврагдсан.","So then, you have been saved by grace through faith.",
 [["Тэгэхлээр","so then"],["та нар","you (plural)"],["итгэлээр дамжин","through faith (-ээр дамжин: by way of)"],["хайр ивээлээр","by grace (хайр ивээл = loving favour)"],["аврагдсан","were saved (аврах save + -гд- passive)"]],
 "💡 Passive -гд-: аврах = save → аврагдах = be saved. «-аар⁴» = by, through: итгэлээр, хайр ивээлээр."),
("1 John 1:9 – 1 Иохан 1:9","Харин бид гэм нүглээ улайн гэмшвэл Тэрбээр итгэмжит, зөвт тул бидний гэм нүглийг уучилж, биднийг зөвт бус бүхнээс цэвэрлэнэ.","But if we confess our sins and repent, he is faithful and righteous, so he forgives our sins and cleanses us from all that is not righteous.",
 [["Харин","but"],["бид","we"],["гэм нүглээ","our sins (-ээ: our own)"],["улайн","confessing (улайх + -н: and)"],["гэмшвэл","if (we) repent (гэмших + -вэл “if”)"],["Тэрбээр","He"],["итгэмжит","faithful"],["зөвт","righteous, just"],["тул","because, since (after the reason)"],["бидний гэм нүглийг","our sins (object)"],["уучилж","forgives and"],["биднийг","us"],["зөвт бус бүхнээс","from all that is not righteous (бус = not; -ээс from)"],["цэвэрлэнэ","will cleanse"]],
 "💡 «-вал⁴» = if: гэмшвэл = if (we) repent. «бус» after a word = not, un-: зөвт бус = unrighteous."),
("Romans 10:9 – Ром 10:9","Иймд Есүсийг Эзэн хэмээн амаараа хүлээн зөвшөөрч, Бурхан Түүнийг үхлээс амилуулсан гэдэгт чин сэтгэлээсээ итгэвэл чи аврагдах болно.","So if you confess with your mouth that Jesus is Lord and believe with all your heart that God raised him from death, you will be saved.",
 [["Иймд","therefore, so"],["Есүсийг Эзэн хэмээн","that Jesus is Lord (X-ийг Y хэмээн = X as Y)"],["амаараа","with your mouth"],["хүлээн зөвшөөрч","confess, acknowledge and"],["Бурхан","God"],["Түүнийг","him"],["үхлээс","from death"],["амилуулсан","raised to life (амилах live again → амилуулах make live)"],["гэдэгт","in (the fact) that"],["чин сэтгэлээсээ","with all your heart, sincerely"],["итгэвэл","if you believe"],["чи","you"],["аврагдах болно","will be saved"]],
 "💡 «… гэдэгт итгэх» = to believe *that* … (гэдэг + -т for итгэх). «хэмээн» is the literary form of «гэж»."),
("Acts 16:31 – Үйлс 16:31","Эзэн Есүст итгэгтүн! Тэгвэл чи аврагдана. Танай гэр бүлийнхэн ч мөн адил.","Believe in the Lord Jesus! Then you will be saved. Your family too.",
 [["Эзэн Есүст","in the Lord Jesus (-т for итгэх)"],["итгэгтүн","believe! (solemn command -гтүн)"],["Тэгвэл","then, in that case"],["чи","you"],["аврагдана","will be saved"],["Танай гэр бүлийнхэн","your family, your household"],["ч","also, too"],["мөн адил","the same, likewise"]],
 "💡 «-гтун/-гтүн» = solemn command (Bible style). Everyday Mongolian: «Итгээрэй!»"),
]
SENT=[("Бурхан хүн төрөлхтнийг хайрласан.","God loved humankind.","John 3:16"),("Бурхан цорын ганц Хүүгээ өгсөн юм.","God gave his one and only Son.","John 3:16"),("Хүүд итгэдэг бүхэн мөхөхгүй.","Everyone who believes in the Son will not perish.","John 3:16"),("Хүүд итгэдэг бүхэн мөнх амьтай болно.","Everyone who believes in the Son will have eternal life.","John 3:16"),
("Бурхан бол хайр юм.","God is love.","1 John 4:8"),("Бусдыг хайрладаггүй хүн Бурханыг мэддэггүй.","The person who does not love others does not know God.","1 John 4:8"),
("Бурхан эхлээд биднийг хайрласан.","God loved us first.","1 John 4:19"),("Бурхан биднийг хайрласан тул бид хайрладаг.","We love because God loved us.","1 John 4:19"),
("Христ бидний төлөө үхсэн.","Christ died for us.","Romans 5:8"),("Бурхан хайр энэрлээ харуулсан билээ.","God showed his love.","Romans 5:8"),
("Гэм нүглийн хөлс төлбөр нь үхэл.","The wages of sin is death.","Romans 6:23"),("Бурханы үнэгүй бэлэг нь мөнх амь билээ.","God’s free gift is eternal life.","Romans 6:23"),
("Та нар хайр ивээлээр аврагдсан.","You were saved by grace.","Ephesians 2:8"),("Та нар итгэлээр дамжин аврагдсан.","You were saved through faith.","Ephesians 2:8"),
("Тэрбээр итгэмжит, зөвт.","He is faithful and righteous.","1 John 1:9"),("Тэрбээр бидний гэм нүглийг уучилна.","He forgives our sins.","1 John 1:9"),("Тэрбээр биднийг цэвэрлэнэ.","He will cleanse us.","1 John 1:9"),
("Бурхан Түүнийг үхлээс амилуулсан.","God raised him from death.","Romans 10:9"),("Чин сэтгэлээсээ итгэвэл чи аврагдах болно.","If you believe with all your heart, you will be saved.","Romans 10:9"),
("Эзэн Есүст итгэгтүн!","Believe in the Lord Jesus!","Acts 16:31"),("Тэгвэл чи аврагдана.","Then you will be saved.","Acts 16:31")]
secs=[{"p":["Bible text: Стандарт монгол орчуулга (СМО / MSV), Mongolian Union Bible Society – used with permission. The New Testament books are still marked as drafts on msv.bible, so small changes may come. English: our own close translation."]}]
vocab=[];seen=set()
for h,mn,en,t,tip in V:
    secs.append({"h":h,"exf":True,"ex":[[mn,en]],"t":[["Word","Meaning"]]+t,"p2":[tip]})
    for w in t:
        if w[0] not in seen:seen.add(w[0]);vocab.append(w)
import random;random.seed(3)
mc=[]
pick=[0,4,6,8,10,12,15,17,19]
for k in pick:
    mn,en,ref=SENT[k];others=[x[1] for x in SENT if x[1]!=en];o=[en]+random.sample(others,2)
    mc.append({"q":"«"+mn+"» ("+ref+") means …","o":o,"a":0})
M={"sections":secs,"sent":[[a,b,"💗"] for a,b,_ in SENT],"vocab":vocab,"mc":mc}
json.dump(M,open('/home/claude/work/msv_love.json','w'),ensure_ascii=False)
print(len(vocab),len(mc))
