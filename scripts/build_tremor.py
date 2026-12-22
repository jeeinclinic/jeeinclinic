# -*- coding: utf-8 -*-
"""얼굴떨림(/face/tremor/) 페이지 생성. 실행: cd scripts && python3 build_tremor.py && python3 apply_nav.py
원장 칼럼 가이드라인(결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌) 적용.
의료법 제56조 제2항 취지: 치료 효과 단정·타 기관 비교·후기·가격/이벤트 없음. (조문 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/face/tremor/"
OUT = os.path.join(bf.ROOT, "face", "tremor", "index.html")

S_RO = ("Rosenstengel C 외. Hemifacial spasm: conservative and surgical treatment options. Dtsch Arztebl Int 2012", "https://pubmed.ncbi.nlm.nih.gov/23264807/")
S_TA = ("Tambasco N 외. Botulinum toxin for the treatment of hemifacial spasm: an update on clinical studies. Toxins 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8706367")
S_BA = ("Banik R, Miller NR. Chronic myokymia limited to the eyelid is a benign condition. J Neuroophthalmol 2004", "https://pubmed.ncbi.nlm.nih.gov/15662242/")
S_SP = ("StatPearls. Eyelid Myokymia (2023)", "https://www.ncbi.nlm.nih.gov/books/NBK560595/")
S_GO = ("Gong Y 외. Acupuncture treatment of facial spasm: an overview of systematic reviews. Medicine 2022", "https://pubmed.ncbi.nlm.nih.gov/36550879/")
S_LI = ("Lim HG 외. Research trend in Korean medicine treatment for hemifacial spasm. J Acupunct Res 2023", "https://koreascience.kr/article/JAKO202325743207778.pdf")
S_MAYO = ("Mayo Clinic. Eye twitching", "https://www.mayoclinic.org/symptoms/tingling/basics/causes/sym-20050838")
S_MEDL = ("MedlinePlus. Eyelid twitch", "https://medlineplus.gov/ency/article/000756.htm")
S_EYE = ("EyeWiki. Eyelid myokymia", "https://eyewiki.aao.org/Eyelid_Myokymia")

PLEDGE = [
    ("떨림의 종류부터 가립니다", "일시적인 눈꺼풀 떨림인지, 한쪽 얼굴로 번지는 떨림인지, 양쪽 눈이 감기는 떨림인지 문진과 진찰로 구분합니다."),
    ("의과 확인이 필요하면 먼저 안내합니다", "떨림이 몇 주 이상 계속되거나 얼굴 힘 빠짐·시야 이상이 함께 있으면 신경과·안과 진료를 먼저 권해 드립니다."),
    ("치료 방법은 설명 후 정합니다", "침·정안침·전자뜸·부항·약침·물리치료 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="얼굴이나 눈꺼풀이 떨리는 이유는 무엇인가요?",
         paras=["얼굴이 떨리는 경우는 피로·스트레스·카페인과 관련된 일시적인 눈꺼풀 떨림이 흔하고, 한쪽 얼굴 근육이 반복해 경련하는 안면경련처럼 확인이 필요한 경우도 있습니다.",
                "떨림은 부위와 양상으로 종류를 나눌 수 있으며, 아래 표는 구분의 기준이지 스스로 진단하는 도구가 아닙니다."],
         tables=[("얼굴 떨림의 종류", ["구분", "양상", "특징"], [
             ["눈꺼풀 잔떨림(근육잔떨림)", "주로 한쪽 아래 눈꺼풀이 가늘게 떨리고, 몇 분에서 몇 주 사이 저절로 좋아지는 경우가 많음", "피로, 불안, 스트레스, 운동, 카페인이 유발 요인으로 알려져 있고 약물이 원인일 수도 있음"],
             ["안검경련", "양쪽 눈을 자주 깜박이다 눈이 꽉 감기는 상태로 진행할 수 있음", "원인이 뇌 기저핵의 이상으로 추정되는 근육긴장이상증의 하나"],
             ["안면경련", "한쪽 눈 주위에서 시작해 뺨과 입 쪽으로 번질 수 있는 불수의적 수축", "대개 뇌간에서 나오는 안면신경이 혈관에 눌려 생기며, 50~60대에 흔하고 여성에게 더 많음"],
             ["그 밖의 경우", "운동 틱, 안면신경 손상 뒤 회복 과정의 이상 연결, 근육 경련을 일으키는 약물", "병력과 신경학적 진찰로 구분"]])],
         after=["안면경련의 유병률은 인구 10만 명당 약 10명으로 보고됩니다. 눈꺼풀이 떨리는 대부분의 경우는 안면경련이 아니라 일시적인 눈꺼풀 잔떨림입니다."],
         srcs=[S_SP, S_MAYO, S_TA]),
    dict(q="눈꺼풀이나 얼굴이 떨릴 때 병원에 가야 하는 경우는 언제인가요?",
         paras=["눈꺼풀이 가끔 떨리는 것은 보통 저절로 좋아지지만, 몇 주 이상 계속되거나 한쪽 얼굴로 번지거나 눈이 저절로 감기거나 얼굴 힘이 빠지면 진료를 받아 원인을 확인하셔야 합니다."],
         bullets=["떨림이 몇 주 이상 계속되거나 점점 심해짐",
                  "눈꺼풀을 넘어 뺨과 입꼬리까지 떨림이 번짐",
                  "눈이 저절로 꽉 감기거나 시야가 가려짐",
                  "눈꺼풀이 처지거나 눈이 붉어지고 분비물이 나옴",
                  "떨림과 함께 얼굴 힘 빠짐, 말 어눌함, 복시, 얼굴 저림이 있음 (신경과 또는 응급실)",
                  "새로 먹기 시작한 약 뒤에 떨림이 시작됨 (처방한 의료진과 상의)"],
         after=["눈꺼풀에만 오래 있는 떨림 환자 15명을 12개월 이상 지켜본 보고에서 신경 질환의 첫 징후였던 경우는 없었고, 1명이 안면경련으로 이어졌습니다. 이는 한 기관의 소규모 후향 자료여서 모든 사례에 적용되지는 않습니다."],
         srcs=[S_MEDL, S_EYE, S_BA]),
    dict(q="안면경련은 어떻게 진단하고 어떤 치료를 하나요?",
         paras=["안면경련은 증상과 신경학적 진찰로 진단하고 필요하면 뇌 MRI로 다른 원인을 가리며, 의과에서는 보툴리눔 독소 주사를 먼저 쓰고 수술로 혈관의 눌림을 풀어 주는 미세혈관감압술을 선택할 수 있습니다."],
         tables=[("안면경련의 의과 치료", ["치료", "보고된 경과", "주의할 점"], [
             ["보툴리눔 독소 주사", "연구에 따라 73~98%에서 완화가 보고되었고 효과는 약 12주 지속되어 보통 3~4개월마다 반복합니다.", "일시적인 안면 약화 23%, 복시 17%, 눈꺼풀 처짐 15%가 보고되었습니다."],
             ["미세혈관감압술", "성공률은 약 85%로 보고되며, 한 보고에서 재발은 4%였습니다.", "청력 저하 1.5~8%, 영구 안면마비 0.7~0.9%, 지연성 안면마비 3~8%가 보고되었습니다."]])],
         after=["치료 선택은 신경과·신경외과·안과 진료에서 정하며, 이 수치는 해당 연구 대상에서 보고된 값으로 개인에게 그대로 적용되지 않습니다."],
         srcs=[S_RO, S_TA]),
    dict(q="한방 치료가 얼굴 떨림에 도움이 되나요?",
         paras=["안면경련에 침 같은 한방 치료를 쓴 연구는 질이 낮고 사례 보고 중심이어서, 도움이 된다고 단정할 근거는 아직 부족합니다."],
         bullets=["침 치료 체계적 문헌고찰 정리: 안면경련에 침을 쓴 체계적 문헌고찰 8편이 방법론 평가에서 '매우 낮은 질'로 평가되었고, 저자들은 널리 권고하려면 고품질 연구가 필요하다고 밝혔습니다.",
                  "한의 치료 연구 동향: 2000~2022년 임상 논문 14편(사례 보고 13편, 사례 보고와 무작위 시험 병합 1편, 환자 95명)을 정리한 연구에서 침이 중심이었고 한약·약침·매선 등도 쓰였습니다. 14편 중 11편이 10례 미만이고 치료 기간과 횟수를 적지 않은 논문도 있어 저자들도 효능과 안전성 근거가 불충분하다고 했습니다.",
                  "따라서 한방 치료는 보툴리눔 독소 주사나 수술을 대신한다고 말할 수 없고, 의과 치료를 받고 계시면 병행 여부를 담당 의료진과 함께 상의하는 것이 좋습니다."],
         srcs=[S_GO, S_LI]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["지인한의원은 떨림이 시작된 시기와 부위, 지속 시간, 유발 요인(피로·카페인·복용 약), 눈 증상과 얼굴 힘 빠짐 여부를 여쭙고 얼굴 근육의 움직임과 긴장을 진찰합니다.",
                "진찰 결과 신경과·안과 등 다른 진료과 확인이 먼저 필요해 보이면 그렇게 안내해 드립니다. 한의 진료가 적합하다고 판단되면 침, 정안침, 전자뜸, 부항, 약침, 물리치료 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 방법들이 떨림을 줄인다는 근거는 앞의 답변처럼 아직 충분하지 않습니다.",
                "침·전자뜸·부항은 떨리는 부위뿐 아니라 그 부위와 연결된 경락선상의 경혈에도 함께 사용하며, 목·어깨와 눈 주위의 긴장도 함께 살핍니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["침", "가는 침으로 경혈과 근육을 자극하는 치료. 떨리는 부위와 연결된 경락선상의 경혈도 함께 선택", "눈 주위 피부 상태, 멍이 잘 드는지, 얼굴·목 근육의 긴장"],
             ["정안침", "경혈과 근육을 자극해 혈류·림프 순환과 표정 근육의 긴장 완화를 돕는 침", "표정 근육의 움직임과 긴장, 좌우 차이"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["부항", "부항컵으로 피부를 당겨 경혈과 근육 부위를 자극하는 치료. 경락선상의 부위에 사용", "피부 상태, 멍이 잘 드는지, 복용 중인 약"],
             ["약침", "한약재 추출 성분을 경혈이나 통증 부위에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"],
             ["물리치료", "전기 자극·온열 등 기기를 이용한 보조 치료", "얼굴·목 부위 긴장, 피부 상태, 기기 사용에 주의할 점"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없고, 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("정안침 안내", "/facial-palsy/jeongan/"), ("약침 안내", "/treatments/"), ("치료기기 안내", "/special/devices/")],
         srcs=[]),
    dict(q="일상에서 떨림을 줄이려면 무엇을 확인하면 되나요?",
         paras=["눈꺼풀 떨림은 수면 부족, 눈 피로, 카페인, 알코올, 스트레스 같은 유발 요인을 줄이면 좋아지는 경우가 많다고 정리되며, 떨림이 생긴 상황을 기록해 오시면 진료에 도움이 됩니다."],
         bullets=["수면과 휴식: 충분히 주무시고 화면을 오래 볼 때는 눈을 쉬게 해 주세요.",
                  "카페인·알코올·니코틴: 마신 양과 떨림이 시작된 시점이 관련 있는지 살펴보세요.",
                  "눈 표면 자극: 눈이 건조하거나 따갑고 빛에 예민한지 확인해 보세요.",
                  "복용 중인 약: 편두통약 등 일부 약이 떨림을 일으킬 수 있으니 진료 때 알려 주세요.",
                  "떨림 기록: 언제, 얼마나, 어느 쪽에서 생기는지 메모하거나 짧은 영상으로 남겨 오시면 종류를 가리는 데 도움이 됩니다."],
         srcs=[S_MAYO, S_SP, S_EYE]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "눈꺼풀이 가끔 떨리는 것은 피로·스트레스·카페인과 관련된 흔한 현상으로 보통 저절로 좋아집니다.",
    "떨림이 몇 주 이상 계속되거나 한쪽 얼굴로 번지거나 눈이 저절로 감기면 신경과·안과에서 원인을 확인받으세요.",
    "안면경련은 대개 얼굴 신경이 혈관에 눌려 생기며, 의과에서는 보툴리눔 독소 주사와 수술을 씁니다.",
    "한방 치료는 사례 보고 중심이라 떨림에 도움이 된다고 단정할 근거가 아직 부족합니다.",
    "지인한의원은 진찰 후 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "떨림의 종류와 원인, 지속 기간, 복용 중인 약에 따라 확인할 것과 진료 방향이 달라질 수 있어 진찰 후 방향을 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 6편 중 4편이 2021년 이후 문헌이며, 안면경련에 한방 치료를 쓴 연구는 사례 보고가 중심입니다."
REFS = [
    dict(name="Hemifacial spasm: conservative and surgical treatment options", author="Rosenstengel C, Matthes M, Baldauf J, et al.", journal="Deutsches Ärzteblatt International", year="2012",
         doi="10.3238/arztebl.2012.0667",
         vancouver="Rosenstengel C, Matthes M, Baldauf J, Fleck S, Schroeder H. Hemifacial spasm: conservative and surgical treatment options. Dtsch Arztebl Int. 2012;109(41):667-673. doi:10.3238/arztebl.2012.0667. PMID: 23264807."),
    dict(name="Botulinum toxin for the treatment of hemifacial spasm: an update on clinical studies", author="Tambasco N, Filidei M, Nigro P, et al.", journal="Toxins", year="2021",
         doi="10.3390/toxins13120881",
         vancouver="Tambasco N, Filidei M, Nigro P, Parnetti L, Simoni S. Botulinum toxin for the treatment of hemifacial spasm: an update on clinical studies. Toxins (Basel). 2021;13(12):881. doi:10.3390/toxins13120881. PMID: 34941718."),
    dict(name="Chronic myokymia limited to the eyelid is a benign condition", author="Banik R, Miller NR", journal="Journal of Neuro-Ophthalmology", year="2004",
         doi="10.1097/00041327-200412000-00003",
         vancouver="Banik R, Miller NR. Chronic myokymia limited to the eyelid is a benign condition. J Neuroophthalmol. 2004;24(4):290-292. doi:10.1097/00041327-200412000-00003. PMID: 15662242."),
    dict(name="Eyelid myokymia", author="StatPearls", journal="StatPearls Publishing", year="2023",
         url="https://www.ncbi.nlm.nih.gov/books/NBK560595/",
         vancouver="Eyelid myokymia. In: StatPearls [Internet]. Treasure Island (FL): StatPearls Publishing; 2023 Aug."),
    dict(name="Acupuncture treatment of facial spasm: an overview of systematic reviews", author="Gong Y, Li X, Zhou X, et al.", journal="Medicine (Baltimore)", year="2022",
         doi="10.1097/MD.0000000000032182",
         vancouver="Gong Y, Li X, Zhou X, Pan T, Wang H, Chen C, et al. Acupuncture treatment of facial spasm: an overview of systematic reviews. Medicine (Baltimore). 2022;101(50):e32182. doi:10.1097/MD.0000000000032182. PMID: 36550879."),
    dict(name="Research trend in Korean medicine treatment for hemifacial spasm", author="Lim HG, Heo ES, Woo SH, et al.", journal="Journal of Acupuncture Research", year="2023",
         doi="10.13045/jar.2023.00073",
         vancouver="Lim HG, Heo ES, Woo SH, Lee JH, Kim JS, Choi SH, et al. Research trend in Korean medicine treatment for hemifacial spasm. J Acupunct Res. 2023;40(3):201-213. doi:10.13045/jar.2023.00073."),
]

LEAD = ("눈꺼풀이나 얼굴이 떨리는 것은 피로·스트레스·카페인과 관련된 일시적인 눈꺼풀 떨림이 흔하지만, 한쪽 얼굴로 번지거나 몇 주 이상 계속되면 안면경련 같은 질환일 수 있어 확인이 필요합니다. "
        "그래서 떨림의 종류부터 가리고, 한방 치료는 진찰 후 필요한 방법을 정하며 효과를 단정할 근거는 아직 부족합니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "얼굴떨림 — 눈꺼풀·얼굴 떨림의 종류와 진료 안내 | 부천 지인한의원"
    desc = "눈꺼풀·얼굴이 떨리는 이유를 눈꺼풀 잔떨림, 안검경련, 안면경련으로 나누어 보고 병원에 가야 하는 신호, 의과 치료와 한방 치료 근거의 한계, 진료 방법을 부천 지인한의원이 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* TREM:START */" + bf.CSS + bc.EXTRA_CSS + "  /* TREM:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "얼굴떨림 — 눈꺼풀·얼굴 떨림의 종류와 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "얼굴떨림", "alternateName": ["안면경련", "눈꺼풀 떨림", "안검근육잔떨림", "hemifacial spasm", "eyelid myokymia"]},
           "citation": [{"@type": "ScholarlyArticle", "name": r["name"], "author": r["author"], "isPartOf": r["journal"], "datePublished": r["year"],
                         "sameAs": ("https://doi.org/" + r["doi"]) if r.get("doi") else r["url"]} for r in REFS]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    def qh(i, d):
        h = bc.qa_html(i, d)
        if d.get("links"):
            lk = " · ".join('<a href="%s">%s</a>' % (u, esc(n)) for n, u in d["links"])
            h = h.replace("</div></div></details>", '<p class="memo">자세히 보기 · %s</p></div></div></details>' % lk, 1)
        return h
    qa = "\n  ".join(qh(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    refs = "".join('<li>%s <a href="%s" target="_blank" rel="noopener nofollow">원문</a></li>' % (esc(r["vancouver"]), ("https://doi.org/" + r["doi"]) if r.get("doi") else r["url"]) for r in REFS)
    summ = "".join("<li>%s</li>" % esc(s) for s in SUMMARY5)
    art = """<article>
  <div class="eyebrow">안면부질환 · 얼굴떨림</div>
  <h1>얼굴이 씰룩거려서<br><em style="font-style:normal;color:var(--seal)">신경쓰이시나요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/facial-tremor-illustration.webp" alt="부천한의원 얼굴떨림" width="1200" height="800" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 이미지입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">얼굴떨림 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:30px">환자를 위한 요약</h2>
  <ol class="sum5">%s</ol>
  <p class="src">%s</p>
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <h2 class="h2b" style="margin-top:30px">참고문헌</h2>
  <p class="src" style="margin-top:0">%s</p>
  <ol class="refs">%s</ol>
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 치료는 진찰 후 의료진과 상담하세요.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <h2>안면부 관련 다른 안내</h2>
  <div class="sib"><a href="/face/cheekbone-pain/">광대통증</a><a href="/face/periorbital-pain/">눈주위통증</a><a href="/face/asymmetry/">안면비대칭</a><a href="/face/sensory-disorder/">얼굴감각장애</a><a href="/face/tremor/" aria-current="page">얼굴떨림</a><a href="/facial-palsy/">구안와사</a><a href="/trigeminal-neuralgia/">삼차신경통</a></div>
</article>""" % (esc(LEAD), pledge, qa, summ, esc(INDIV), gen, esc(REFS_NOTE), refs)
    rest = src[he + len("</head>"):]
    a0, a1 = rest.index("<article>"), rest.index("</article>") + len("</article>")
    page = head + "</head>" + rest[:a0] + art + rest[a1:]
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in (mwp, faq))
    page = page.replace("</head>", ld + "</head>", 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    sm = os.path.join(bf.ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if URL not in s:
        s = s.replace("</urlset>", "<url><loc>%s</loc></url>\n</urlset>" % URL)
        open(sm, "w", encoding="utf-8").write(s)
    print("written", OUT)


if __name__ == "__main__":
    build()
