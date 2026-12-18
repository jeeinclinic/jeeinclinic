# -*- coding: utf-8 -*-
"""눈주위통증(/face/periorbital-pain/) 페이지 생성. 실행: cd scripts && python3 build_periorbital.py && python3 apply_nav.py
원장 칼럼 가이드라인(결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌) 적용.
의료법 제56조 제2항 취지: 치료 효과 단정·타 기관 비교·후기·가격/이벤트 없음. (조문 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/face/periorbital-pain/"
OUT = os.path.join(bf.ROOT, "face", "periorbital-pain", "index.html")

PLEDGE = [
    ("눈 쪽 문제인지 먼저 가려 봅니다", "시력 변화, 충혈, 눈을 움직일 때의 통증처럼 안과 확인이 먼저 필요한 신호가 있는지 문진과 진찰로 살핍니다."),
    ("의과 확인이 필요하면 안내합니다", "안과나 신경과 진료가 먼저 필요해 보이면 해당 진료를 먼저 권해 드립니다."),
    ("치료 방법은 설명 후 정합니다", "침·전자뜸·부항·약침·봉침·물리치료 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="눈 주위가 아픈데, 어디가 문제일까요?",
         paras=["눈 주위 통증은 눈 피로, 두통 질환, 신경, 시신경 등 여러 곳에서 올 수 있어 한 가지로 단정할 수 없습니다. 눈 겉모습이 정상이어도 생길 수 있어 함께 나타나는 증상으로 원인 후보를 나눕니다.",
                "아래 표는 진료 때 먼저 확인하는 기준을 간단히 정리한 것이며, 표만으로 원인을 판단할 수는 없습니다."],
         tables=[("눈주위통증 원인 후보와 확인하는 것", ["구분", "자주 보는 양상", "함께 확인하는 것"], [
             ["눈 표면·눈 피로", "뻑뻑하고 화끈거리거나 이물감이 있고, 화면을 오래 본 뒤 심해짐", "화면 사용 시간, 건조감, 목·어깨 뻐근함"],
             ["군발두통", "한쪽 눈 주위가 극심하게 아프고, 15~180분 이어졌다가 사라지는 발작", "같은 쪽 눈물·충혈·콧물, 가만히 있기 어려운 느낌"],
             ["삼차신경", "짧고 전기가 오는 듯한 통증이 반복", "세수·말하기 같은 가벼운 자극으로 시작되는지"],
             ["시신경·눈 속 질환", "눈을 움직일 때 아프고 시력이나 색 구분이 떨어짐, 또는 심한 눈 통증과 두통·구역", "시력 변화, 충혈 — 안과 진료가 먼저"]])],
         srcs=[("Brazis PW 외. The differential diagnosis of pain in the quiet eye. Neurologist 2002", "https://doi.org/10.1097/00127893-200203000-00003"),
               ("Pflipsen M 외. Evaluation of the painful eye. Am Fam Physician 2016", "https://pubmed.ncbi.nlm.nih.gov/27304768/")]),
    dict(q="눈이 피로해서 눈 주위가 아픈 걸까요?",
         paras=["눈이 뻑뻑하고 피로하면서 눈 주위가 아프다면 화면을 오래 보는 생활에서 오는 눈 피로(안정피로, 디지털 눈 피로)를 먼저 생각합니다. 컴퓨터 사용자에서 50% 이상이라는 추정이 있을 만큼 흔합니다.",
                "63편을 모아 분석한 2026년 연구에서 눈 피로의 유병률은 51%였고, 디지털 기기 사용자에서는 90%, 컴퓨터 작업자에서는 77%로 보고되었습니다. 증상은 눈 피로와 건조감, 두통과 함께 목·어깨 통증으로도 나타납니다. 다만 시력이 갑자기 떨어지거나 통증이 심해지면 눈 피로로만 여기지 말고 안과에서 확인하세요."],
         links=[("눈 관련 안내", "/eent/eye/")],
         srcs=[("Sheppard AL, Wolffsohn JS. Digital eye strain. BMJ Open Ophthalmol 2018", "https://pubmed.ncbi.nlm.nih.gov/29963645/"),
               ("Song F 외. Asthenopia: systematic review and meta-analysis. J Glob Health 2026", "https://doi.org/10.7189/jogh.16.04053")]),
    dict(q="한쪽 눈 주위가 극심하게 아프면 군발두통인가요?",
         paras=["한쪽 눈 주위나 관자놀이가 15~180분 동안 극심하게 아프고 같은 쪽 눈물·콧물·눈꺼풀 처짐이 함께 나타나면 군발두통을 의심합니다. 이런 양상이면 신경과 진료로 확인하시기를 권합니다.",
                "국제두통질환분류(ICHD-3) 기준에서 발작은 이틀에 한 번에서 하루 여덟 번까지 나타날 수 있습니다. 인구의 약 0.1%에서 나타나는 비교적 드문 질환이며, 삼차신경통이나 부비동염, 치과 질환으로 오인되는 경우도 있다고 보고됩니다."],
         srcs=[("San-Juan D 외. Cluster headache: an update. Front Pain Res 2024", "https://doi.org/10.3389/fpain.2024.1373528")]),
    dict(q="병원에 먼저 가야 하는 경우는 어떤 때인가요?",
         paras=["눈 통증과 함께 시력이 떨어지면 한의원보다 먼저 안과(응급이면 응급실)에서 확인하세요. 시신경과 눈 속 질환 가운데에는 시간이 지체되면 시력에 영향을 줄 수 있는 것이 있습니다."],
         bullets=["눈 통증과 함께 한쪽 눈의 시력이 떨어지거나 시야가 흐려짐",
                  "눈을 움직일 때 아프고 색이 흐리게 보임",
                  "눈이 붉고 심하게 아프면서 두통·구역·구토가 함께 있음",
                  "눈 주위나 이마에 물집성 발진이 생기고 윗눈꺼풀이 붓는 경우 (대상포진 가능성)",
                  "눈을 다치거나 부딪친 뒤 생긴 통증",
                  "물체가 둘로 보이거나 한쪽 팔다리에 힘이 빠지고 말이 어눌해짐, 갑작스러운 심한 두통"],
         after=["이 목록은 일반적인 안내이며, 판단이 서지 않으면 먼저 의료기관에서 확인받으시는 것이 안전합니다. 한쪽 눈이나 얼굴 통증이 있어도 진찰 소견이 정상이고 다른 단서가 없다면 영상검사의 이득이 작다는 안내가 있어, 검사 여부는 증상에 따라 의료진이 판단합니다."],
         srcs=[("Pflipsen M 외. Evaluation of the painful eye. Am Fam Physician 2016", "https://pubmed.ncbi.nlm.nih.gov/27304768/"),
               ("De Lott LB 외. The changing landscape of optic neuritis. J Neurol 2022", "https://doi.org/10.1007/s00415-020-10352-1")]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["먼저 통증이 언제 시작됐고 눈의 위·뒤·옆 중 어디에 어떻게 나타나는지, 시력 변화나 충혈·눈물, 화면 사용 시간을 자세히 여쭙니다. 그다음 눈 주위와 관자놀이의 압통, 목과 어깨 긴장을 진찰합니다.",
                "진찰 결과 안과나 신경과 확인이 먼저 필요해 보이면 그렇게 안내해 드립니다. 한의 진료가 적합하다고 판단되면 침, 전자뜸, 부항, 약침, 봉침, 물리치료 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 치료를 모두 한꺼번에 하는 것은 아닙니다.",
                "한의학에서는 눈 주위가 아프다고 눈 주위에만 치료하지 않습니다. 침·전자뜸·부항은 아픈 부위뿐 아니라 그 부위와 연결된 경락선상의 경혈에도 함께 사용하므로, 얼굴에서 떨어진 부위에 치료하는 경우도 있습니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["침", "가는 침으로 경혈과 근육을 자극하는 치료. 아픈 부위와 연결된 경락선상의 경혈도 함께 선택", "통증 부위, 관자놀이와 목·어깨의 긴장 정도, 연결된 경락의 반응"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["부항", "부항컵으로 피부를 당겨 경혈과 근육 부위를 자극하는 치료. 경락선상의 부위에 사용", "피부 상태, 멍이 잘 드는지, 복용 중인 약"],
             ["약침", "한약재 추출 성분을 경혈이나 통증 부위에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"],
             ["봉침", "벌독을 정제한 약액을 주입하는 치료", "시술 전 벌독 반응 검사, 알레르기 병력(알레르기가 있으면 시술이 어려울 수 있음)"],
             ["물리치료", "전기 자극·온열 등 기기를 이용한 보조 치료", "통증 양상, 피부 상태, 기기 사용에 주의할 점"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없습니다. 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("봉침 안내", "/special/high-dose-bee-venom/"), ("약침 안내", "/treatments/"), ("치료기기 안내", "/special/devices/")],
         srcs=[]),
    dict(q="진료받기 전에 준비하면 좋은 것이 있나요?",
         paras=["통증 시작 시기, 아픈 위치(눈 위·뒤·옆), 심해지는 때, 눈물·충혈·시력 변화, 하루 화면 사용 시간을 메모해 오시면 원인 후보를 좁히는 데 도움이 됩니다. 안과·신경과 검사 결과도 알려 주세요.",
                "통증이 계속되는데 참기만 하지 마시고 재진을 받으세요. 진료 중에 안과나 신경과 확인이 필요하다고 판단되면 그 이유와 함께 안내해 드립니다."],
         srcs=[]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "눈 주위 통증은 눈 피로, 두통 질환, 신경, 시신경 등 여러 곳에서 올 수 있습니다.",
    "화면을 오래 보는 생활에서 오는 눈 피로는 흔하며, 목·어깨 통증이 함께 나타나기도 합니다.",
    "한쪽 눈 주위가 극심하게 아프고 같은 쪽 눈물·콧물이 함께 있으면 신경과 확인을 권합니다.",
    "눈 통증과 함께 시력이 떨어지면 한의원보다 먼저 안과에서 확인하세요.",
    "치료는 눈 주위만이 아니라 연결된 경락선상에서도 하며, 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "통증의 원인과 정도, 평소 눈 사용 습관, 다른 질환에 따라 경과가 달라질 수 있어 진찰 후 진료 방향을 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI)로 통일했습니다. 6편 중 3편이 2021년 이후 문헌입니다. 각 논문은 PubMed·PMC·학술지 페이지에서 서지를 확인했습니다."
REFS = [
    dict(name="Evaluation of the painful eye", author="Pflipsen M, Massaquoi M, Wolf S", journal="American Family Physician", year="2016",
         url="https://pubmed.ncbi.nlm.nih.gov/27304768/",
         vancouver="Pflipsen M, Massaquoi M, Wolf S. Evaluation of the painful eye. Am Fam Physician. 2016;93(12):991-8. PMID: 27304768."),
    dict(name="Clinical review: the differential diagnosis of pain in the quiet eye", author="Brazis PW, Lee AG, Stewart M, Capobianco D", journal="The Neurologist", year="2002",
         doi="10.1097/00127893-200203000-00003",
         vancouver="Brazis PW, Lee AG, Stewart M, Capobianco D. Clinical review: the differential diagnosis of pain in the quiet eye. Neurologist. 2002;8(2):82-100. doi:10.1097/00127893-200203000-00003. PMID: 12803694."),
    dict(name="The changing landscape of optic neuritis: a narrative review", author="De Lott LB, Bennett JL, Costello F", journal="Journal of Neurology", year="2021",
         doi="10.1007/s00415-020-10352-1",
         vancouver="De Lott LB, Bennett JL, Costello F. The changing landscape of optic neuritis: a narrative review. J Neurol. 2022;269(1):111-24. doi:10.1007/s00415-020-10352-1. PMID: 33389032."),
    dict(name="Cluster headache: an update on clinical features, epidemiology, pathophysiology, diagnosis, and treatment", author="San-Juan D, Velez-Jimenez K, Hoffmann J, et al.", journal="Frontiers in Pain Research", year="2024",
         doi="10.3389/fpain.2024.1373528",
         vancouver="San-Juan D, Velez-Jimenez K, Hoffmann J, et al. Cluster headache: an update on clinical features, epidemiology, pathophysiology, diagnosis, and treatment. Front Pain Res. 2024;5:1373528. doi:10.3389/fpain.2024.1373528. PMID: 38524268."),
    dict(name="Digital eye strain: prevalence, measurement and amelioration", author="Sheppard AL, Wolffsohn JS", journal="BMJ Open Ophthalmology", year="2018",
         doi="10.1136/bmjophth-2018-000146",
         vancouver="Sheppard AL, Wolffsohn JS. Digital eye strain: prevalence, measurement and amelioration. BMJ Open Ophthalmol. 2018;3(1):e000146. doi:10.1136/bmjophth-2018-000146. PMID: 29963645."),
    dict(name="Clinical manifestations, prevalence, and risk factors of asthenopia: a systematic review and meta-analysis", author="Song F, Liu Y, Zhao Z, et al.", journal="Journal of Global Health", year="2026",
         doi="10.7189/jogh.16.04053",
         vancouver="Song F, Liu Y, Zhao Z, Shang X, Wang Y, Lai M, et al. Clinical manifestations, prevalence, and risk factors of asthenopia: a systematic review and meta-analysis. J Glob Health. 2026;16:04053. doi:10.7189/jogh.16.04053."),
]

LEAD = ("눈 주위 통증은 한 가지 병이 아니라 눈 피로와 눈 표면, 두통 질환, 신경, 시신경 등 여러 곳에서 올 수 있는 증상입니다. "
        "어느 쪽인지에 따라 확인할 것과 진료 방법이 달라서, 시력 변화 같은 안과 확인 신호가 있는지 먼저 살피고 통증의 양상으로 원인 후보를 나누어 보는 것이 순서입니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "눈주위통증 — 원인을 나누어 보는 방법과 진료 안내 | 부천 지인한의원"
    desc = "눈 주위 통증이 눈 피로·두통 질환·신경·시신경 중 어디에서 오는지 나누어 보는 기준과 안과에 먼저 가야 하는 신호, 진료 방법을 부천 지인한의원이 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* PERIORB:START */" + bf.CSS + bc.EXTRA_CSS + "  /* PERIORB:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "눈주위통증 — 원인을 나누어 보는 방법과 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "눈주위통증", "alternateName": ["periorbital pain", "eye pain", "orbital pain"]},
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
  <div class="eyebrow">안면부질환 · 눈주위통증</div>
  <h1>눈 주위가 아파요,<br><em style="font-style:normal;color:var(--seal)">어디가 문제일까요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/periorbital-pain-illustration.webp" alt="부천한의원 눈주위통증" width="1200" height="800" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">눈주위통증 Q&amp;A</h2>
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
  <div class="sib"><a href="/face/cheekbone-pain/">광대통증</a><a href="/face/periorbital-pain/" aria-current="page">눈주위통증</a><a href="/facial-palsy/">구안와사</a><a href="/trigeminal-neuralgia/">삼차신경통</a></div>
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
