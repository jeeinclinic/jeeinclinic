# -*- coding: utf-8 -*-
"""과민성대장증후군(/digestion/ibs/) 페이지 생성. 실행: cd scripts && python3 build_ibs.py && python3 apply_nav.py
질환 소개글 기준: 결론 먼저·Q&A·환자용 요약·개인차 고지·Vancouver 참고문헌. 치료 방법: 침·전자뜸·약침.
침 근거는 메타분석(약 대비 개선)을 적는다. (의료법 제56조 제2항 현행 확인은 law.go.kr 에서 별도 필요)"""
import json, os, re
import build_fees as bf
import build_column as bc
esc = bf.esc
SITE = "https://jeeinclinic.com"
URL = SITE + "/digestion/ibs/"
OUT = os.path.join(bf.ROOT, "digestion", "ibs", "index.html")

S_ACG = ("Lacy BE 외. ACG 과민성대장증후군 진료지침. Am J Gastroenterol 2021", "https://pubmed.ncbi.nlm.nih.gov/33315591/")
S_RO = ("Rome IV 진단기준 요약(MDCalc)", "https://www.mdcalc.com/calc/4007")
S_KIM = ("Kim YS. 국내 과민성대장증후군 진단·치료 현황. J Korean Med Sci 2023", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10125793")
S_YANG = ("Yang Y 외. 과민성대장증후군에 대한 침·뜸 체계적 문헌고찰. Front Public Health 2022", "https://www.frontiersin.org/articles/10.3389/fpubh.2022.1022145/full")
S_ZHOU = ("Zhou J 외. 침이 과민성대장증후군 삶의 질에 미치는 영향. PLoS One 2025", "https://pubmed.ncbi.nlm.nih.gov/39946356/")
S_CHOI = ("Choi Y 외. 2025 서울 합의 과민성장증후군 임상진료지침. J Neurogastroenterol Motil 2025", "https://pure.skku.edu/en/publications/2025-seoul-consensus-on-clinical-practice-guidelines-for-irritabl/")
S_DIET = ("대한소화기학회지 2025. 과민성장증후군에서 식이 요법", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12285321/")

PLEDGE = [
    ("병원 검사가 먼저인 경우를 알려 드립니다", "혈변, 이유 없는 체중 감소, 빈혈, 50세 이후 새로 생긴 증상이 있으면 한의원보다 소화기내과 진료와 검사를 먼저 권해 드립니다."),
    ("치료 방법은 설명 후 정합니다", "침·전자뜸·약침 중 필요한 방법을 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    dict(q="과민성대장증후군은 어떤 병인가요?",
         paras=["과민성대장증후군은 대장에 구조적인 이상이 없는데도 복통과 배변 습관의 변화가 반복되는 기능성 장질환으로, 누구나 겪을 수 있는 흔한 질환입니다.",
                "설사가 두드러지는 경우, 변비가 두드러지는 경우, 둘이 섞여 나타나는 경우로 나누기도 하며, 같은 사람에게서 시기에 따라 양상이 바뀔 수도 있습니다.",
                "삶의 질을 떨어뜨리는 만성 질환이지만 증상이 반복되는 것과 별개로 대장에 염증이나 암이 생기는 병은 아니며, 다만 비슷한 증상을 내는 다른 병과 구분이 필요합니다."],
         srcs=[S_ACG, S_RO]),
    dict(q="어떤 증상이 있으면 과민성대장증후군으로 보나요?",
         paras=["진단은 증상으로 하며, 최근 3개월 동안 평균 주 1일 이상 반복되는 복통이 있고 배변과의 관련·배변 횟수의 변화·대변 모양의 변화 중 두 가지 이상이 함께 있으면 과민성대장증후군 기준(Rome IV)에 해당합니다."],
         tables=[("과민성대장증후군 진단 기준(Rome IV)", ["항목", "내용"], [
             ["복통", "최근 3개월 동안 평균 주 1일 이상 반복되는 복통"],
             ["함께 있어야 하는 변화(2가지 이상)", "① 배변과 관련이 있음 ② 배변 횟수의 변화가 동반됨 ③ 대변 모양의 변화가 동반됨"],
             ["기간", "위 증상이 최근 3개월 동안 충족되고, 증상이 시작된 지 최소 6개월 이전"]])],
         after=["배가 더부룩한 증상은 흔하지만 진단에 꼭 필요한 조건은 아니며, 진단은 병력과 진찰을 중심으로 하고 검사는 필요한 만큼만 합니다. 한의원에서는 진단을 대신하지 않습니다."],
         srcs=[S_RO, S_ACG]),
    dict(q="병원 검사를 먼저 받아야 하는 경우는 언제인가요?",
         paras=["혈변, 이유 없는 체중 감소, 빈혈, 배에서 만져지는 덩어리, 대장암 가족력이 있거나 50세 이후에 새로 증상이 시작된 경우는 과민성대장증후군으로 단정하지 말고 소화기내과에서 검사를 먼저 받으셔야 합니다."],
         bullets=["대변에 피가 섞이거나 검게 나옴",
                  "원인 모를 체중 감소",
                  "혈액검사에서 빈혈이 확인됨",
                  "배에서 덩어리가 만져짐",
                  "직계 가족 중 대장암이 있었고 대장 검진을 받지 않음",
                  "50세 이후 새로 시작했거나 갑자기 배변 습관이 바뀜 (대장내시경 검토 대상)"],
         after=["국내에서는 50세 이상의 배변 습관 변화, 경고 증상, 대장암 가족력이 있을 때 대장내시경을 권하고 있습니다."],
         srcs=[S_RO, S_KIM]),
    dict(q="병원에서는 어떻게 관리하나요?",
         paras=["병원에서는 증상에 맞춰 식이 조절, 섬유소, 페퍼민트 오일, 약물, 심리치료 등을 단계적으로 쓰며, 지침마다 평가가 다르고 근거 수준이 낮은 방법도 많습니다.",
                "아래는 미국소화기학회(ACG) 2021 지침이 제시한 방향으로, 증상 전반을 개선하는 방법에 대한 평가입니다."],
         tables=[("ACG 2021 지침의 평가(증상 전반 개선 기준)", ["방법", "평가"], [
             ["저 FODMAP 식이", "한정된 기간의 시도를 권고"],
             ["수용성 섬유소", "사용을 제안(불용성 섬유소는 제안하지 않음)"],
             ["페퍼민트 오일", "사용을 제안"],
             ["진경제(경련 완화제)", "증상 전반 개선 목적의 사용은 권하지 않음"],
             ["분변 이식", "권하지 않음"]])],
         after=["저 FODMAP 식이는 일부 음식을 제한하는 방식이라 혼자 오래 지속하지 말고 의료진·영양 전문가와 상담해 진행하는 것이 좋습니다. 국내에도 대한소화기기능성질환·운동학회의 2025년 진료지침이 있으며, 약물은 의사의 처방으로 사용합니다."],
         srcs=[S_ACG, S_DIET, S_CHOI]),
    dict(q="침이나 한방 치료는 과민성대장증후군에 근거가 있나요?",
         paras=["침은 약과 비교한 연구에서 증상과 삶의 질 개선이 보고되었습니다."],
         tables=[("침을 다룬 체계적 문헌고찰", ["자료", "내용", "해석할 점"], [
             ["Yang 2022 (무작위시험 31편)", "약과 비교했을 때 증상 점수와 복통, 삶의 질이 개선되었고 근거 확실성은 중간이었습니다.", "31편 중 22편이 눈가림이 없는 시험이었고 비뚤림 위험이 높았습니다."],
             ["Zhou 2025 (무작위시험 14편, 2,038명)", "통상 치료와 비교해 삶의 질이 개선되었습니다. 이상반응은 14편 중 3편만 보고했고 피하 혈종, 복통, 팔다리 냉감, 신경통이 있었습니다.", "대부분 중국에서 이루어졌고 단기 결과 중심이며 대부분 주관적 지표였습니다."]])],
         srcs=[S_YANG, S_ZHOU]),
    dict(q="지인한의원에서는 어떻게 진료하나요?",
         paras=["지인한의원은 복통의 위치와 시기, 배변 횟수와 대변 모양, 식사·스트레스와의 관계, 병원 검사 여부를 여쭙고 배의 상태를 진찰한 뒤 병원 검사가 먼저 필요한지부터 판단합니다.",
                "경고 증상이 있거나 대장 검사를 받은 적이 없는 50세 이상이면 소화기내과 진료를 먼저 권해 드립니다. 한의 진료가 적합하다고 판단되면 침, 전자뜸, 약침 중 환자분의 상태에 맞는 방법을 골라 설명드리며, 이 치료를 모두 한꺼번에 하는 것은 아닙니다.",
                "한의 치료는 배의 불편이라고 해서 배만 다루지 않고 배와 연결된 경락선상의 경혈에도 함께 사용합니다."],
         tables=[("지인한의원의 치료 방법", ["치료", "어떤 치료인가요", "진료 때 확인하는 것"], [
             ["침", "가는 침으로 배와 팔다리의 경혈을 자극하는 치료. 불편한 부위와 연결된 경락선상의 경혈도 함께 선택", "복부 피부 상태, 멍이 잘 드는지, 복용 중인 약"],
             ["전자뜸", "전기 열로 경혈 부위에 따뜻한 자극을 주는 치료. 연기가 나지 않는 방식이며, 침과 같이 경락선상의 경혈에 사용", "열감에 대한 반응, 피부 상태, 사용할 경혈의 위치"],
             ["약침", "한약재 추출 성분을 경혈에 주입하는 치료", "약재 알레르기 여부, 복용 중인 약"]])],
         after=["치료 반응과 경과는 사람마다 다르며 효과를 미리 단정할 수 없고, 어떤 치료도 설명을 듣고 동의하신 뒤에 진행합니다."],
         links=[("약침 안내", "/treatments/"), ("소화장애 안내", "/digestion/")],
         srcs=[]),
    dict(q="진료받을 때 무엇을 준비하면 좋은가요?",
         paras=["복통이 생긴 시기와 배변 횟수, 대변 모양, 먹은 음식과 스트레스·수면 상태를 1~2주 기록해 오시고, 받은 검사 결과와 복용 중인 약을 함께 가져오시면 진료에 도움이 됩니다."],
         bullets=["증상 기록: 복통이 있었던 날과 시간, 설사·변비 여부, 대변 모양(브리스톨 대변 척도)을 적어 주세요.",
                  "음식 기록: 증상이 심해진 날 먹은 음식과 스트레스·수면 상태를 함께 적어 보세요.",
                  "검사 결과: 대장내시경, 혈액검사, 대변검사를 받은 적이 있다면 결과를 가져와 주세요.",
                  "복용 중인 약: 병원 처방약과 영양제, 정장제를 모두 알려 주세요.",
                  "식이 제한: 특정 음식을 빼는 식사를 하고 계시면 기간과 방법을 알려 주세요."],
         after=["증상 기록은 하루 이틀만으로는 패턴을 알기 어려우니 가능하면 1~2주 이상 적어 오시는 것이 좋습니다."],
         srcs=[S_DIET]),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

SUMMARY5 = [
    "과민성대장증후군은 대장에 구조적 이상이 없는데도 복통과 배변 습관의 변화가 반복되는 흔한 기능성 장질환입니다.",
    "혈변, 이유 없는 체중 감소, 빈혈, 50세 이후 새로 생긴 증상은 소화기내과 검사를 먼저 받으세요.",
    "병원에서는 식이 조절, 섬유소, 페퍼민트 오일, 약물, 심리치료 등을 쓰며, 지침마다 평가가 다릅니다.",
    "침은 약과 비교한 연구에서 개선이 보고되었습니다.",
    "지인한의원은 병원 검사 필요 여부를 먼저 살핀 뒤 침·전자뜸·약침 중 필요한 방법을 설명드리고 동의하신 뒤에 진행합니다.",
]
INDIV = "증상의 양상(설사·변비), 기간, 검사 여부, 복용 중인 약에 따라 확인할 것과 진료 방향이 달라질 수 있어 진찰 후 정합니다."
REFS_NOTE = "서식은 Vancouver(저자. 제목. 학술지. 연도;권(호):쪽. DOI. PMID)로 통일했습니다. 5편 중 4편이 2021년 이후 문헌이며, 침 연구는 대부분 단기 결과입니다."
REFS = [
    dict(name="ACG clinical guideline: management of irritable bowel syndrome", author="Lacy BE, et al.", journal="American Journal of Gastroenterology", year="2021",
         doi="10.14309/ajg.0000000000001036",
         vancouver="Lacy BE, Pimentel M, Brenner DM, Chey WD, Keefer LA, Long MD, et al. ACG clinical guideline: management of irritable bowel syndrome. Am J Gastroenterol. 2021;116(1):17-44. doi:10.14309/ajg.0000000000001036. PMID: 33315591."),
    dict(name="Clinical evidence of acupuncture and moxibustion for irritable bowel syndrome: a systematic review and meta-analysis of randomized controlled trials", author="Yang Y, et al.", journal="Frontiers in Public Health", year="2022",
         doi="10.3389/fpubh.2022.1022145",
         vancouver="Yang Y, Rao K, Zhan K, Shen M, Zheng H, Qin S, et al. Clinical evidence of acupuncture and moxibustion for irritable bowel syndrome: a systematic review and meta-analysis of randomized controlled trials. Front Public Health. 2022;10:1022145. doi:10.3389/fpubh.2022.1022145."),
    dict(name="Current status of diagnosis and treatment of irritable bowel syndrome in Korea", author="Kim YS", journal="Journal of Korean Medical Science", year="2023",
         doi="10.3346/jkms.2023.38.e113",
         vancouver="Kim YS. Current status of diagnosis and treatment of irritable bowel syndrome in Korea. J Korean Med Sci. 2023;38(16):e113. doi:10.3346/jkms.2023.38.e113. PMID: 37096306."),
    dict(name="The effect of acupuncture on quality of life in patients with irritable bowel syndrome: a systematic review and meta-analysis", author="Zhou J, et al.", journal="PLoS One", year="2025",
         doi="10.1371/journal.pone.0314678",
         vancouver="Zhou J, Lamichhane N, Xu Z, Wang J, Quynh VD, Huang J, et al. The effect of acupuncture on quality of life in patients with irritable bowel syndrome: a systematic review and meta-analysis. PLoS One. 2025;20(2):e0314678. doi:10.1371/journal.pone.0314678. PMID: 39946356."),
    dict(name="2025 Seoul Consensus on clinical practice guidelines for irritable bowel syndrome", author="Choi Y, et al.", journal="Journal of Neurogastroenterology and Motility", year="2025",
         doi="10.5056/jnm25007",
         vancouver="Choi Y, Youn YH, Kang SJ, Shin JE, Cho YS, Jung YS, et al. 2025 Seoul Consensus on clinical practice guidelines for irritable bowel syndrome. J Neurogastroenterol Motil. 2025;31(2):133-169. doi:10.5056/jnm25007."),
]

LEAD = ("과민성대장증후군은 대장에 구조적인 이상이 없는데도 복통과 배변 습관의 변화가 반복되는 흔한 기능성 장질환이며, 혈변·체중 감소·빈혈·50세 이후 새 증상이 있으면 병원 검사가 먼저입니다. "
        "침은 약과 비교한 연구에서 개선이 보고되었고, 지인한의원은 병원 검사 필요 여부를 살핀 뒤 침·전자뜸·약침 중 필요한 방법을 설명드립니다.")


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "과민성대장증후군 — 진단 기준과 병원 검사, 침 치료 근거, 진료 안내 | 부천 지인한의원"
    desc = "과민성대장증후군의 진단 기준(Rome IV)과 병원 검사가 먼저인 경고 증상, 병원 관리 방법, 침 치료 근거의 한계와 침·전자뜸·약침 진료 방법을 부천 지인한의원이 근거 문헌과 함께 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", URL)
    head = head.replace("</style>", "  /* IBS:START */" + bf.CSS + bc.EXTRA_CSS + "  /* IBS:END */\n</style>", 1)
    faq_items = [(d["q"], bc.a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")) for d in QA] + list(GENERAL)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": URL + "#webpage", "url": URL,
           "name": "과민성대장증후군 — 진단 기준과 병원 검사, 침 치료 근거, 진료 안내", "inLanguage": "ko",
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": {"@type": "MedicalCondition", "name": "과민성대장증후군", "alternateName": ["과민성장증후군", "irritable bowel syndrome", "IBS", "과민성대장"]},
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
  <div class="eyebrow">내과 · 소화장애 · 과민성대장증후군</div>
  <h1>배가 아프고 화장실 가는 일이<br><em style="font-style:normal;color:var(--seal)">자꾸 반복되시나요?</em></h1>
  <p class="lead concl">%s</p>
  <figure class="fig" style="margin:0 0 18px"><img src="/images/irritable-bowel-illustration.webp" alt="부천한의원 과민성대장증후군" width="1200" height="675" loading="lazy" style="width:100%%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center">※ 이해를 돕기 위한 이미지입니다.</figcaption></figure>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">과민성대장증후군 Q&amp;A</h2>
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
  <h2>소화장애 관련 다른 안내</h2>
  <div class="sib"><a href="/digestion/ibs/" aria-current="page">과민성대장증후군</a><a href="/digestion/">소화장애</a></div>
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
