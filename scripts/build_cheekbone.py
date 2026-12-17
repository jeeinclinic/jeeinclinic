# -*- coding: utf-8 -*-
"""광대통증(/face/cheekbone-pain/) 페이지 생성. 실행: cd scripts && python3 build_cheekbone.py && python3 apply_nav.py
원장 칼럼 가이드라인(결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌) 적용.
의료법 제56조 제2항 취지: 치료 효과 단정·타 기관 비교·후기·가격/이벤트 없음. (조문 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/face/cheekbone-pain/"
OUT = os.path.join(bf.ROOT, "face", "cheekbone-pain", "index.html")

PLEDGE = [
    ("원인 후보를 먼저 나눕니다", "부비동, 턱관절과 씹는 근육, 치아, 신경 중 어느 쪽에 가까운지 문진과 진찰로 가려 봅니다."),
    ("의과·치과 확인이 필요하면 안내합니다", "코 증상이 뚜렷하거나 치아 문제가 의심되거나 신경학적 신호가 있으면 해당 진료를 먼저 권해 드립니다."),
    ("치료 방법은 설명 후 정합니다", "침·뜸·부항·약침·봉침·물리치료 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="광대뼈 주변이 아픈데, 어디가 문제일까요?",
         paras=["한 곳으로 단정할 수 없습니다. 광대뼈 주변 통증은 크게 부비동, 턱관절과 씹는 근육, 치아, 신경(삼차신경)에서 올 수 있어서, 통증의 양상과 함께 나타나는 증상으로 원인 후보를 나누어 봅니다.",
                "얼굴 통증은 겹치는 증상이 많아 환자분이 '코 때문인 것 같다'고 느끼셔도 다른 원인인 경우가 있습니다. 아래 표는 진료 때 먼저 확인하는 기준을 간단히 정리한 것이며, 표만으로 원인을 판단할 수는 없습니다."],
         tables=[("광대통증 원인 후보와 확인하는 것", ["구분", "자주 보는 양상", "함께 확인하는 것"], [
             ["부비동", "눌리는 듯 묵직한 느낌", "코막힘, 콧물·후비루, 냄새가 둔해짐"],
             ["턱관절·씹는 근육", "턱을 움직이거나 씹거나 이를 악물 때 통증이 달라짐", "입 벌림, 턱 소리, 이 악무는 습관"],
             ["치아", "치과 진료로 먼저 확인이 필요한 경우가 있음", "치과 검진 여부, 치아 자극 반응"],
             ["삼차신경", "짧고 전기가 오는 듯한 찌릿한 통증이 반복", "세수·말하기·씹기 같은 가벼운 자극으로 유발되는지"]])],
         srcs=[("Banigo A 외. Orofacial pain. BMJ 2018", "https://doi.org/10.1136/bmj.k1517"),
               ("Peng KP 외. J Pain Res 2022", "https://doi.org/10.2147/JPR.S294404")]),
    dict(q="코 때문인 것 같은데, 부비동염이 맞을까요?",
         paras=["코막힘이나 콧물 같은 코 증상 없이 얼굴 통증이나 압박감만 있는 경우, 부비동 질환이 원인인 경우는 드물다고 보고됩니다. 부비동염은 코 증상과 함께 나타나는지를 보고 판단하는 것이 기본입니다.",
                "얼굴 통증은 부비동염의 대표 증상이 아니라는 보고가 있고, 부비동염으로 생각했지만 편두통 등 다른 원인이었던 경우도 적지 않다고 합니다. 반대로 누런 콧물과 코막힘이 오래 이어지거나 호전됐다가 다시 나빠진다면 이비인후과 진료로 확인하시는 것이 좋습니다."],
         srcs=[("Banigo A 외. Orofacial pain. BMJ 2018", "https://doi.org/10.1136/bmj.k1517"),
               ("De Corso E 외. Facial pain: sinus or not? 2018", "https://doi.org/10.14639/0392-100X-1721")]),
    dict(q="씹을 때 광대 쪽이 아프면 턱관절 문제일까요?",
         paras=["씹거나 입을 벌리거나 이를 악물 때 통증이 달라진다면 턱관절과 씹는 근육을 먼저 살펴봅니다. 턱관절·씹는 근육 통증을 진단하는 국제 기준(DC/TMD)은 통증이 턱의 움직임이나 기능, 이 악물기 같은 습관에 따라 달라지는지를 필수로 확인하도록 합니다.",
                "진찰에서는 관자놀이 쪽 근육(측두근)과 볼 쪽 씹는 근육(교근)을 눌러 환자분이 느끼는 통증과 같은 통증이 나타나는지, 통증이 근육 밖으로 퍼지거나 다른 곳으로 느껴지는지를 확인합니다. 턱관절 질환은 인구의 약 5~12%에서 나타난다고 보고됩니다."],
         srcs=[("Schiffman E 외. DC/TMD. J Oral Facial Pain Headache 2014", "https://doi.org/10.11607/jop.1151")]),
    dict(q="얼굴 한쪽이 찌릿하면 삼차신경통인가요?",
         paras=["짧은 시간(수 초에서 2분 이내) 전기가 오는 듯 찌르는 통증이 한쪽 얼굴에서 반복되고, 세수·양치·말하기·바람 같은 가벼운 자극으로 시작된다면 삼차신경통을 의심합니다. 이런 양상이면 한의원 진료와 별개로 신경과 등에서 뇌 MRI 확인을 받으시기를 권합니다.",
                "삼차신경통이 의심되는 모든 환자에게 조영제를 쓴 뇌 MRI를 권고하는 이유는 종양 등 다른 원인을 가려내기 위해서입니다. 통증이 양쪽에 나타나거나 좌우가 바뀌는 경우에는 삼차신경통이 아닌 다른 질환(턱관절장애, 군발두통 등)일 가능성을 먼저 따져 봅니다."],
         after=["삼차신경통은 지인한의원 삼차신경통 안내 페이지에서 따로 설명하고 있습니다."],
         srcs=[("Amaechi O. Trigeminal neuralgia: rapid evidence review. Am Fam Physician 2025", "https://pubmed.ncbi.nlm.nih.gov/40378323/"),
               ("Pergolizzi JV 외. Cureus 2024", "https://doi.org/10.7759/cureus.61898")]),
    dict(q="병원에 먼저 가야 하는 경우는 어떤 때인가요?",
         paras=["다음 중 하나라도 있으면 한의원보다 먼저 응급실이나 해당 과 진료를 받으세요. 얼굴 통증이 단순한 근육·관절 문제가 아닐 수 있는 신호입니다."],
         bullets=["얼굴을 부딪치거나 다친 뒤 생긴 통증, 얼굴뼈가 움푹 들어간 느낌",
                  "눈 주위가 붓거나 시야가 흐려지고 물체가 둘로 보임, 고열이 동반됨",
                  "한쪽 팔다리에 힘이 빠지거나 말이 어눌해짐, 갑작스러운 심한 두통",
                  "얼굴 한쪽의 감각이 뚜렷이 둔해지거나 통증이 양쪽으로 번짐",
                  "이가 욱신거리거나 잇몸이 붓는 등 치과 증상이 함께 있음 (치과 진료 우선)"],
         after=["이 목록은 일반적인 안내이며, 판단이 서지 않으면 먼저 의료기관에서 확인받으시는 것이 안전합니다."],
         srcs=[("Pergolizzi JV 외. Cureus 2024", "https://doi.org/10.7759/cureus.61898")]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["먼저 통증이 언제 시작됐고, 어느 쪽에 어떤 양상으로 나타나며, 씹을 때나 입을 벌릴 때 달라지는지, 코 증상이나 치과 진료 이력이 있는지 자세히 여쭙니다. 그다음 압통 부위, 입 벌림과 턱 움직임, 목과 어깨 긴장을 진찰합니다.",
                "진찰 결과 의과나 치과 확인이 먼저 필요해 보이면 그렇게 안내해 드립니다. 한의 진료가 적합하다고 판단되면 침, 뜸, 부항, 약침, 봉침, 물리치료 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 치료를 모두 한꺼번에 하는 것은 아닙니다.",
                "한의학에서는 얼굴이 아프다고 얼굴에만 치료하지 않습니다. 침·뜸·부항은 아픈 부위뿐 아니라 그 부위와 연결된 경락선상의 경혈에도 함께 사용하므로, 얼굴에서 떨어진 부위에 치료하는 경우도 있습니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["침", "가는 침으로 경혈과 근육을 자극하는 치료. 아픈 부위와 연결된 경락선상의 경혈도 함께 선택", "통증 부위, 씹는 근육과 목·어깨의 긴장 정도, 연결된 경락의 반응"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["부항", "부항컵으로 피부를 당겨 경혈과 근육 부위를 자극하는 치료. 경락선상의 부위에 사용", "피부 상태, 멍이 잘 드는지, 복용 중인 약"],
             ["약침", "한약재 추출 성분을 경혈이나 통증 부위에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"],
             ["봉침", "벌독을 정제한 약액을 주입하는 치료", "시술 전 벌독 반응 검사, 알레르기 병력(알레르기가 있으면 시술이 어려울 수 있음)"],
             ["물리치료", "전기 자극·온열 등 기기를 이용한 보조 치료", "통증 양상, 피부 상태, 기기 사용에 주의할 점"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없습니다. 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("봉침 안내", "/special/high-dose-bee-venom/"), ("약침 안내", "/treatments/"), ("치료기기 안내", "/special/devices/")],
         srcs=[]),
    dict(q="진료받기 전에 준비하면 좋은 것이 있나요?",
         paras=["통증이 시작된 시기, 아픈 위치, 하루 중 심해지는 때, 씹거나 말할 때의 변화, 코막힘·콧물 여부를 메모해 오시면 원인 후보를 좁히는 데 도움이 됩니다. 치과나 이비인후과에서 검사를 받으셨다면 결과와 처방 내용도 알려 주세요.",
                "한 가지 방향으로 관리해 본 뒤 4주쯤 지나도 나아지지 않으면 원인 후보를 다시 따져 보는 것이 좋다는 안내가 있습니다. 통증이 계속되는데 참기만 하지 마시고 재진을 받으세요."],
         srcs=[("Banigo A 외. Orofacial pain. BMJ 2018", "https://doi.org/10.1136/bmj.k1517")]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "광대뼈 주변 통증은 부비동, 턱관절·씹는 근육, 치아, 신경 중 여러 곳에서 올 수 있습니다.",
    "코 증상 없이 얼굴 통증만 있으면 부비동염 가능성은 높지 않고, 씹을 때 달라지면 턱관절과 씹는 근육을 살펴봅니다.",
    "짧고 전기가 오는 듯한 찌릿한 통증이 반복되면 신경과에서 MRI 확인을 권합니다.",
    "외상 후 통증, 시야 변화, 신경학적 증상이 있으면 먼저 병원에서 확인받으세요.",
    "치료는 얼굴만이 아니라 연결된 경락선상에서도 하며, 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "통증의 원인과 정도, 나이와 체질, 다른 질환에 따라 사람마다 다르므로 진찰 후 진료 방향을 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI)로 통일했습니다. 6편 중 3편이 2022년 이후 문헌입니다. 각 논문은 PubMed·PMC·학술지 페이지에서 서지를 확인했습니다."
REFS = [
    dict(name="Trigeminal neuralgia: rapid evidence review", author="Amaechi O", journal="American Family Physician", year="2025",
         url="https://pubmed.ncbi.nlm.nih.gov/40378323/",
         vancouver="Amaechi O. Trigeminal neuralgia: rapid evidence review. Am Fam Physician. 2025;111(5):427-32. PMID: 40378323."),
    dict(name="The challenges in clinical diagnosis of trigeminal neuralgia: a review", author="Pergolizzi JV, LeQuang JAK, EL-Tallawy SN, Ahmed RS, Wagner M, Varrassi G", journal="Cureus", year="2024",
         doi="10.7759/cureus.61898",
         vancouver="Pergolizzi JV, LeQuang JAK, EL-Tallawy SN, Ahmed RS, Wagner M, Varrassi G. The challenges in clinical diagnosis of trigeminal neuralgia: a review. Cureus. 2024;16(6):e61898. doi:10.7759/cureus.61898. PMID: 38978896."),
    dict(name="A review of current perspectives on facial presentations of primary headaches", author="Peng KP, Benoliel R, May A", journal="Journal of Pain Research", year="2022",
         doi="10.2147/JPR.S294404",
         vancouver="Peng KP, Benoliel R, May A. A review of current perspectives on facial presentations of primary headaches. J Pain Res. 2022;15:1613-21. doi:10.2147/JPR.S294404. PMID: 35685300."),
    dict(name="Orofacial pain", author="Banigo A, Watson D, Ram B, Ah-See K", journal="BMJ", year="2018",
         doi="10.1136/bmj.k1517",
         vancouver="Banigo A, Watson D, Ram B, Ah-See K. Orofacial pain. BMJ. 2018;361:k1517. doi:10.1136/bmj.k1517."),
    dict(name="Facial pain: sinus or not?", author="De Corso E, Kar M, Cantone E, et al.", journal="Acta Otorhinolaryngologica Italica", year="2018",
         doi="10.14639/0392-100X-1721",
         vancouver="De Corso E, Kar M, Cantone E, Lucidi D, Settimi S, Mele D, et al. Facial pain: sinus or not? Acta Otorhinolaryngol Ital. 2018;38(6):485-96. doi:10.14639/0392-100X-1721. PMID: 30623894."),
    dict(name="Diagnostic criteria for temporomandibular disorders (DC/TMD) for clinical and research applications", author="Schiffman E, et al.", journal="Journal of Oral & Facial Pain and Headache", year="2014",
         doi="10.11607/jop.1151",
         vancouver="Schiffman E, et al. Diagnostic criteria for temporomandibular disorders (DC/TMD) for clinical and research applications: recommendations of the International RDC/TMD Consortium Network and Orofacial Pain Special Interest Group. J Oral Facial Pain Headache. 2014;28(1):6-27. doi:10.11607/jop.1151. PMID: 24482784."),
]

LEAD = ("광대뼈 주변 통증은 한 가지 병이 아니라 부비동, 턱관절과 씹는 근육, 치아, 신경 등 여러 곳에서 올 수 있는 증상입니다. "
        "어느 쪽인지에 따라 확인할 것과 진료 방법이 달라서, 통증의 양상과 함께 나타나는 증상으로 원인 후보를 먼저 나누어 보는 것이 순서입니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "광대통증 — 원인을 나누어 보는 방법과 진료 안내 | 부천 지인한의원"
    desc = "광대뼈 주변 통증이 부비동·턱관절·치아·삼차신경 중 어디에서 오는지 나누어 보는 기준과 병원에 먼저 가야 하는 신호, 진료 방법을 부천 지인한의원이 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* CHEEK:START */" + bf.CSS + bc.EXTRA_CSS + "  /* CHEEK:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "광대통증 — 원인을 나누어 보는 방법과 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "광대통증(안면통)", "alternateName": ["orofacial pain", "facial pain", "cheekbone pain"]},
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
  <div class="eyebrow">안면부질환 · 광대통증</div>
  <h1>광대뼈 주변이 아파요,<br><em style="font-style:normal;color:var(--seal)">어디가 문제일까요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/cheekbone-pain-illustration.webp" alt="광대뼈 주변 통증을 표현한 일러스트. 한쪽 뺨을 손으로 감싼 사람의 광대 부위에 통증 표시가 있고, 오른쪽 원 안에 두개골에서 광대뼈의 위치가 표시되어 있다." width="1200" height="800" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">광대통증 Q&amp;A</h2>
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
  <div class="sib"><a href="/face/cheekbone-pain/" aria-current="page">광대통증</a><a href="/facial-palsy/">구안와사</a><a href="/trigeminal-neuralgia/">삼차신경통</a><a href="/rhinitis/">비염</a></div>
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
