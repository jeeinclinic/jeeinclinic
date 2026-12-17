# -*- coding: utf-8 -*-
"""천식(/internal/respiratory/asthma/) 페이지 생성. 실행: cd scripts && python3 build_asthma.py && python3 apply_nav.py
질환 소개글 기준: 결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌. 치료 방법: 침·전자뜸·약침·봉침(물리치료 제외).
경쟁 의원 페이지의 문장·구성·주장은 쓰지 않고 검증된 문헌으로 새로 썼다. (의료법 제56조 제2항 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/internal/respiratory/asthma/"
OUT = os.path.join(bf.ROOT, "internal", "respiratory", "asthma", "index.html")

S_GINA = ("Global Initiative for Asthma. 2025 GINA Report", "https://ginasthma.org/2025-gina-strategy-report/")
S_NHIS = ("배균섭. 꾸준한 관리가 필요한 천식: 치료제와 치료방법. 건강보험 2023.9", "https://www.nhis.or.kr/static/alim/paper/oldpaper/202309/sub/section2_7.html")
MSD_URL = "https://www.msdmanuals.com/ko/home/%ED%8F%90-%EB%B0%8F-%EA%B8%B0%EB%8F%84-%EC%9E%A5%EC%95%A0/%EC%B2%9C%EC%8B%9D/%EC%B2%9C%EC%8B%9D-%EC%98%88%EB%B0%A9-%EB%98%90%EB%8A%94-%EC%B9%98%EB%A3%8C%EB%A5%BC-%EC%9C%84%ED%95%9C-%EC%95%BD%EB%AC%BC"
S_MSD = ("MSD 매뉴얼 일반인용. 천식 치료 및 발작 예방을 위한 약물 (2025.12 검토)", MSD_URL)
S_AMC = ("서울아산병원. 소아천식 이해와 치료법", "https://www.amc.seoul.kr/asan/healthtv/video/videoDetail.do?videoId=845")
S_PANG = ("Pang J 외. Complement Ther Med 2023", "https://doi.org/10.1016/j.ctim.2023.102956")
S_WANG = ("Wang J 외. Front Med 2025", "https://doi.org/10.3389/fmed.2025.1626830")

PLEDGE = [
    ("흡입 치료는 그대로 유지하도록 안내합니다", "처방받은 조절제와 증상 완화제는 임의로 줄이거나 중단하지 않도록 안내하고, 한의 치료는 병행하는 보조 치료로 설명드립니다."),
    ("병원 진료가 먼저인 경우를 알려 드립니다", "증상 완화제를 써도 좋아지지 않거나 말하기 힘들 정도로 숨이 찬 경우 등은 한의원보다 응급 진료를 먼저 권해 드립니다."),
    ("치료 방법은 설명 후 정합니다", "침·전자뜸·약침·봉침 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="천식은 어떤 병인가요?",
         paras=["천식은 기도에 만성 염증이 생기고 기도가 좁아져 숨참, 쌕쌕거림, 기침이 반복되는 호흡기 질환입니다. 먼지·찬 공기·감기 같은 자극에 증상이 심해지는 경우가 많습니다.",
                "쌕쌕거리는 소리 없이 운동할 때나 밤에만 기침이 나는 형태도 있어, 천식으로 진단받지 못하고 지나가는 경우가 있습니다. 치료하지 않고 두면 갑작스러운 호흡곤란으로 응급실을 찾게 되거나 기도 염증이 지속될 수 있습니다.",
                "유전적 요인이 중요해서 천식 환자의 25~80%에서 가족력이 있다는 보고가 있습니다."],
         srcs=[S_AMC, S_NHIS]),
    dict(q="어떤 증상이 있으면 천식을 의심하나요?",
         paras=["쌕쌕거림, 숨참, 가슴 답답함, 반복되는 기침 중 하나 이상이 먼지·찬 공기·운동·감기 뒤에 되풀이되면 천식을 의심합니다. 증상만으로 감기나 다른 호흡기 질환과 구별하기 어려워 병원에서 검사로 확인합니다."],
         bullets=["밤이나 새벽에 기침이 나거나 숨이 찬다",
                  "감기를 앓은 뒤 기침과 쌕쌕거림이 오래간다",
                  "운동하거나 찬 공기를 마시면 숨이 찬다",
                  "먼지, 꽃가루, 동물 털에 노출되면 증상이 심해진다"],
         after=["진단은 증상 확인과 폐기능 검사 등으로 이루어지며, 한의원에서는 진단을 대신하지 않습니다."],
         srcs=[S_AMC, S_MSD]),
    dict(q="천식 치료의 기본은 무엇인가요?",
         paras=["천식 치료의 기본은 기도 염증을 가라앉히는 흡입 스테로이드 같은 조절제를 꾸준히 쓰는 것입니다. 국제 천식 지침(GINA)은 성인과 청소년에게 속효성 기관지확장제(SABA) 단독 치료를 권고하지 않고, 흡입 스테로이드가 포함된 치료를 권고합니다.",
                "약은 역할에 따라 조절제와 증상 완화제로 나뉩니다."],
         tables=[("천식 약의 두 가지 역할", ["구분", "역할", "사용 방법"], [
             ["조절제(흡입 스테로이드 등)", "기도 염증을 가라앉혀 증상과 악화를 줄입니다", "증상이 없어도 규칙적으로 사용"],
             ["증상 완화제(속효성 기관지확장제 등)", "좁아진 기도를 빠르게 넓혀 증상을 덜어 줍니다", "증상이 생겼을 때 필요한 만큼 사용"]])],
         after=["증상이 2~3개월 잘 조절되면 의료진이 최소 용량을 찾기 위해 치료 단계를 낮추고, 조절이 안 되면 단계를 높입니다. 어떤 약이든 임의로 중단하면 증상이 다시 심해질 수 있습니다."],
         srcs=[S_GINA, S_NHIS]),
    dict(q="병원 진료나 응급 진료가 먼저 필요한 때는 언제인가요?",
         paras=["평소 쓰던 증상 완화제로도 좋아지지 않거나 권장량보다 더 많이 써야 할 것 같다면 한의원보다 먼저 병원 진료를 받으세요. 천식 악화 신호이며 빠른 치료가 필요한 상태일 수 있습니다."],
         bullets=["증상 완화제를 써도 숨참이 가라앉지 않는다",
                  "말을 이어가기 힘들 정도로 숨이 찬다",
                  "입술이나 손톱이 파랗게 변한다",
                  "열이 나면서 누런 가래와 함께 숨참이 심해진다"],
         after=["이 목록은 일반적인 안내이며, 판단이 서지 않으면 응급실 또는 119에 먼저 연락하는 것이 안전합니다."],
         srcs=[S_MSD]),
    dict(q="한의 치료는 천식에 어떤 역할을 하나요?",
         paras=["한의 치료는 흡입 치료를 대신하는 것이 아니라 병행하는 보조 치료입니다. 침 치료를 천식에 적용한 연구가 있으나 아직 근거가 충분하지 않아, 더 많은 고품질 연구가 필요하다는 것이 연구진의 결론입니다.",
                "성인 천식에서 가짜침과 비교한 무작위대조시험 16편의 메타분석(2023)에서 침 치료군은 FEV1%(1초간 내쉬는 공기량의 예측치 대비 비율)가 평균 6.11 높았고(95% 신뢰구간 0.54~11.68, 603명), 천식 삶의 질 점수(AQLQ)는 7.26 높았습니다(358명). 다만 FEV1% 결과는 연구 간 차이가 매우 컸습니다(I² 93%).",
                "소아 천식에서 표준 치료에 침을 더한 연구 16편(1,675명)의 메타분석(2025)에서는 FEV1이 개선되었으나 FEV1/FVC와 삶의 질(PAQLQ)에서는 뚜렷한 효과가 없었고, 비뚤림 위험이 커서 실제 효과는 다를 수 있다고 평가했습니다."],
         after=["연구 결과는 집단의 평균이며, 한의 치료가 천식을 완치하거나 약을 줄여 준다는 뜻이 아닙니다."],
         srcs=[S_PANG, S_WANG]),
    dict(q="지인한의원에서는 어떤 치료를 하나요?",
         paras=["먼저 증상이 언제부터 어떤 때 심해지는지, 사용 중인 흡입제와 병원 검사 결과, 복용 중인 약과 알레르기 병력을 자세히 여쭙니다. 병원 치료를 유지하면서 한의 치료가 보조로 적합한지 판단한 뒤, 침·전자뜸·약침·봉침 중 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
                "한의학에서는 아픈 곳이나 불편한 곳에만 치료하지 않습니다. 침·뜸은 해당 부위뿐 아니라 연결된 경락선상의 경혈에도 함께 사용합니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["침", "가는 침으로 경혈을 자극하는 치료. 해당 부위와 연결된 경락선상의 경혈도 함께 선택", "현재 증상, 복용 중인 약, 침 치료 경험"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 경락선상의 경혈에도 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["약침", "한약재 추출 성분을 경혈에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"],
             ["봉침", "벌독을 정제한 약액을 주입하는 치료", "시술 전 벌독 반응 검사, 알레르기 병력(천식·알레르기 질환 포함, 상태에 따라 시술이 어려울 수 있음)"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없습니다. 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("봉침 안내", "/special/high-dose-bee-venom/"), ("약침 안내", "/treatments/")],
         srcs=[]),
    dict(q="치료 기간과 비용은 어떻게 되나요?",
         paras=["천식은 한 번에 끝나는 병이 아니라 증상을 조절하며 오래 관리하는 질환이어서, 치료 기간은 증상 조절 정도에 따라 달라집니다. 정해진 횟수를 약속드릴 수 없고, 경과를 보며 치료 계획을 조정합니다.",
                "진료비는 치료 종류와 보험 적용 여부에 따라 달라지므로 진료비 안내 페이지에서 확인하실 수 있습니다."],
         links=[("진료비 안내", "/clinic/fees/")],
         srcs=[S_NHIS]),
    dict(q="일상에서 증상 악화를 줄이려면 어떻게 하나요?",
         paras=["천식을 악화시키는 요인(먼지, 꽃가루, 찬 공기, 담배 연기 등)을 파악해 피하고, 호흡기 감염을 막는 것이 기본입니다. 호흡기 감염은 천식의 주요 악화 요인이어서 인플루엔자와 폐렴구균 예방접종이 권장됩니다.",
                "증상이 나타나는 시간과 상황, 증상 완화제를 쓴 횟수를 기록해 두면 진료 때 치료 단계를 조정하는 데 도움이 됩니다."],
         srcs=[S_NHIS, S_MSD]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "천식은 기도에 만성 염증이 생겨 숨참, 쌕쌕거림, 기침이 반복되는 질환입니다.",
    "치료의 기본은 흡입 스테로이드 같은 조절제를 꾸준히 쓰는 것이며, 임의로 중단하지 않습니다.",
    "증상 완화제를 써도 숨참이 가라앉지 않거나 말하기 힘들면 먼저 응급 진료를 받으세요.",
    "침 치료의 천식 연구는 있으나 근거가 충분하지 않아, 한의 치료는 병행하는 보조 치료로 설명드립니다.",
    "침·전자뜸·약침·봉침은 진찰 후 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "증상의 정도와 원인, 나이와 복용 중인 약, 알레르기 병력에 따라 사람마다 반응이 다르므로 진찰 후 치료 방향을 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI)로 통일했습니다. 5편 모두 2023년 이후 자료입니다."
REFS = [
    dict(name="2025 GINA Report: Global Strategy for Asthma Management and Prevention", author="Global Initiative for Asthma", journal="GINA", year="2025",
         url="https://ginasthma.org/2025-gina-strategy-report/",
         vancouver="Global Initiative for Asthma. Global strategy for asthma management and prevention (2025 update). GINA; 2025."),
    dict(name="꾸준한 관리가 필요한 천식: 치료제와 치료방법", author="배균섭", journal="건강보험(국민건강보험공단)", year="2023",
         url="https://www.nhis.or.kr/static/alim/paper/oldpaper/202309/sub/section2_7.html",
         vancouver="배균섭. 꾸준한 관리가 필요한 천식: 치료제와 치료방법. 건강보험(국민건강보험공단) 의약품 안전사용 정보. 2023년 9월호."),
    dict(name="천식 치료 및 발작 예방을 위한 약물", author="Ortega VE, Chiarella SE", journal="MSD 매뉴얼 일반인용", year="2025",
         url=MSD_URL,
         vancouver="Ortega VE, Chiarella SE. 천식 치료 및 발작 예방을 위한 약물. MSD 매뉴얼 일반인용. 2025년 12월 2일 검토."),
    dict(name="Clinical evidence for acupuncture for adult asthma: systematic review and meta-analysis of randomised sham/placebo-controlled trials", author="Pang J, Shergis JL, Zheng L, Liu S, Guo X, Zhang AL, Lin L, Xue CC, Wu L", journal="Complementary Therapies in Medicine", year="2023",
         doi="10.1016/j.ctim.2023.102956",
         vancouver="Pang J, Shergis JL, Zheng L, Liu S, Guo X, Zhang AL, et al. Clinical evidence for acupuncture for adult asthma: systematic review and meta-analysis of randomised sham/placebo-controlled trials. Complement Ther Med. 2023;75:102956. doi:10.1016/j.ctim.2023.102956."),
    dict(name="Effectiveness and safety of acupuncture and related therapies for pediatric asthma: a systematic review and meta-analysis", author="Wang J, Fan S, Su K, Zhang J, Lu X, Guo S, Hu S", journal="Frontiers in Medicine", year="2025",
         doi="10.3389/fmed.2025.1626830",
         vancouver="Wang J, Fan S, Su K, Zhang J, Lu X, Guo S, et al. Effectiveness and safety of acupuncture and related therapies for pediatric asthma: a systematic review and meta-analysis. Front Med. 2025;12:1626830. doi:10.3389/fmed.2025.1626830."),
]

LEAD = ("천식은 기도에 만성 염증이 생겨 숨참과 쌕쌕거림, 기침이 반복되는 질환이며, 치료의 기본은 흡입 스테로이드 같은 조절제를 꾸준히 쓰는 것입니다. "
        "한의 치료는 이를 대신하지 않고 병행하는 보조 치료로, 지인한의원은 침·전자뜸·약침·봉침 중 필요한 방법을 설명드린 뒤 동의하시면 진행합니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "천식 — 치료의 기본과 한의 치료의 역할, 진료 안내 | 부천 지인한의원"
    desc = "천식의 증상과 치료의 기본(흡입 스테로이드), 병원 응급 진료가 필요한 신호, 침·전자뜸·약침·봉침을 병행하는 한의 치료의 역할을 부천 지인한의원이 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* ASTHMA:START */" + bf.CSS + bc.EXTRA_CSS + "  /* ASTHMA:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "천식 — 치료의 기본과 한의 치료의 역할, 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "천식", "alternateName": ["asthma", "bronchial asthma", "기관지천식"]},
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
  <div class="eyebrow">내과 · 폐기관지 · 천식</div>
  <h1>숨이 차고 쌕쌕거려요,<br><em style="font-style:normal;color:var(--seal)">천식일까요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/asthma-illustration.webp" alt="천식을 표현한 일러스트. 가슴에 손을 얹고 숨쉬기 힘들어하는 사람, 정상 기관지와 염증으로 좁아진 천식 기관지의 단면 비교, 주요 증상(숨참·기침·쌕쌕거림·가슴 답답함)과 관리 방법 아이콘이 담겨 있다." width="1200" height="800" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">천식 Q&amp;A</h2>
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
  <h2>폐기관지 관련 다른 안내</h2>
  <div class="sib"><a href="/internal/respiratory/asthma/" aria-current="page">천식</a><a href="/rhinitis/">비염</a></div>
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
