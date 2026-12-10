# -*- coding: utf-8 -*-
"""부분다이어트케어(/diet/partial-care/) 페이지 생성. python3 scripts/build_partial_care.py && python3 scripts/apply_nav.py (scripts/에서)
의료법 제56조 제2항 준수: 치료 효과·감량 수치 단정 없음, 연구 결과 수치 미게재."""
import json, os, re
import build_fees as bf
esc = bf.esc
OUT = os.path.join(bf.ROOT, "diet", "partial-care", "index.html")
REV = ("박정식 2021, 한방비만학회지 21(1):42–48", "https://doi.org/10.15429/jkomor.2021.21.1.42")

PLEDGE = [
    ("고민 부위와 몸 상태를 함께 봅니다", "배·옆구리·허벅지처럼 신경 쓰이는 부위와 함께 체질, 식습관, 활동량, 출산·갱년기 같은 몸의 변화를 살핍니다."),
    ("원장이 직접 상담합니다", "지금의 생활과 걱정되는 점을 충분히 듣고 이은혜 원장이 직접 상담합니다."),
    ("치료 방법은 설명 후 정합니다", "한약·침·약침 중 어떤 방법을 쓸지 진찰 후 이유를 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    ("부분 다이어트 케어는 무엇을 하나요?",
     ["특정 부위에 살이 남아 고민하시는 분들을 위해 몸 상태를 진찰하고, 한약·침·약침 가운데 필요한 방법을 상담해 드립니다. 어느 부위가 고민인지뿐 아니라 식습관, 활동량, 출산이나 갱년기 같은 변화도 함께 살핍니다.",
      "치료 방법은 진찰 후 설명을 듣고 동의하신 것부터 시작합니다."],
     "", []),
    ("산삼비만약침은 어떤 치료인가요?",
     ["산삼복합약침을 복부 등 경혈에 시술하는 약침 치료입니다. 한방비만학회지의 연구 동향 리뷰(2021)에서는 산삼, 우황, 사향, 웅담으로 구성한 약침으로 소개하며, 임상 연구에서는 천추(ST25), 석문(CV5), 관원(CV4), 중극(CV3) 같은 복부 경혈에 시술했습니다.",
      "연구마다 약침 성분과 시술 방법이 다를 수 있어, 지인한의원에서는 진찰 후 시술 부위와 횟수를 정합니다."],
     "", [REV]),
    ("산삼비만약침에 대한 연구는 어느 정도 있나요?",
     ["위 리뷰는 산삼복합약침과 비만 치료를 다룬 연구 7편을 정리했습니다. 동물실험이 3편, 임상연구가 4편이며, 임상연구는 소수의 환자를 보고한 증례 중심입니다. 약침과 함께 매선이나 온열요법을 병행한 보고도 있습니다.",
      "저자는 리뷰에서 더 큰 규모의 임상연구가 필요하다고 밝히고 있습니다."],
     "", [REV]),
    ("어느 부위에 몇 회 시술하나요?",
     ["고민 부위, 체질, 건강 상태를 진찰한 뒤 정합니다. 같은 부위라도 사람에 따라 방법이 달라질 수 있어 일률적인 횟수는 안내드리지 않습니다.",
      "비용은 비용안내 페이지에서 확인하실 수 있습니다."],
     "", []),
    ("시술 전에 알려드려야 할 것이 있나요?",
     ["복용 중인 약, 임신·수유 여부, 지병, 약침이나 봉침을 맞고 불편했던 경험이 있다면 미리 알려 주세요. 몸 상태에 맞지 않으면 시술하지 않고, 시술 중 불편하시면 바로 말씀해 주세요."],
     "", []),
    ("한약과 함께 받을 수도 있나요?",
     ["상태에 따라 한약, 침, 약침을 함께 쓰기도 합니다. 필요한 방법과 순서는 진찰 후 정합니다."],
     "", []),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

EXTRA_CSS = ".memo a{color:var(--pine);text-decoration:underline;text-underline-offset:2px}\n"


def block(i, d):
    q, paras, note, srcs = d
    body = "".join("<p>%s</p>" % esc(p) for p in paras)
    if srcs:
        body += '<p class="memo">참고 자료 · ' + " / ".join('<a href="%s" target="_blank" rel="noopener nofollow">%s</a>' % (esc(u), esc(n)) for n, u in srcs) + "</p>"
    if q.startswith("어느 부위"):
        body += '<p class="memo">비용 · <a href="/clinic/fees/">비용안내 보기</a></p>'
    return ('<details class="qa" id="q%d"%s><summary><span class="q">Q</span>%s</summary><div class="a"><span class="aa">A</span><div>%s</div></div></details>'
            % (i + 1, " open" if i == 0 else "", esc(q), body))


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "부분다이어트케어·산삼비만약침 안내 | 부천 지인한의원"
    desc = "배·옆구리·허벅지 등 고민 부위 상담과 산삼비만약침 안내. 한방비만학회지 리뷰를 바탕으로 부천 지인한의원이 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com/diet/partial-care/")
    head = head.replace("</style>", "  /* PC:START */" + bf.CSS + EXTRA_CSS + "  /* PC:END */\n</style>", 1)
    faq = [(d[0], " ".join(d[1])) for d in QA] + list(GENERAL)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    art = """<article>
  <div class="eyebrow">다이어트 · 부분다이어트케어</div>
  <h1>신경 쓰이는 부위가<br><em style="font-style:normal;color:var(--seal)">따로 있으시다면</em></h1>
  <p class="lead">배, 옆구리, 허벅지처럼 특정 부위가 늘 마음에 걸리시나요? 고민 부위와 몸 상태를 함께 진찰하고, 한약·침·약침 가운데 필요한 방법을 상담해 드립니다. 산삼비만약침도 이 가운데 하나입니다.</p>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">부분다이어트·산삼비만약침 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 치료는 의료진과 상담하세요.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <h2>다이어트의 다른 안내</h2>
  <div class="sib"><a href="/diet/">다이어트한약</a><a href="/diet/partial-care/" aria-current="page">부분다이어트케어</a><a href="/diet/anorexia/">거식증</a></div>
</article>""" % (pledge, qa, gen)
    rest = src[he + len("</head>"):]
    a0, a1 = rest.index("<article>"), rest.index("</article>") + len("</article>")
    page = head + "</head>" + rest[:a0] + art + rest[a1:]
    page = page.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(ld, ensure_ascii=False), 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    print("written", OUT)

if __name__ == "__main__":
    build()
