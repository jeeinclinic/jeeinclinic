# -*- coding: utf-8 -*-
"""안구건조(/eent/eye/dry-eye/) 페이지 생성. python3 scripts/build_dryeye.py && python3 scripts/apply_nav.py (scripts/에서)
의료법 제56조 제2항 준수: 치료 효과 단정·'전문의' 강조·타 기관 비교·논문 성과 과장 없음."""
import json, os, re
import build_fees as bf
esc = bf.esc
OUT = os.path.join(bf.ROOT, "eent", "eye", "dry-eye", "index.html")

PLEDGE = [
    ("건조해지는 이유를 나누어 봅니다", "눈물이 부족한지, 눈물이 빨리 마르는지, 눈 표면이 예민해졌는지를 문진과 진찰로 먼저 살펴봅니다."),
    ("생활환경과 함께 봅니다", "화면을 보는 시간, 냉난방 바람, 수면, 평소 쓰는 안약처럼 눈의 건조에 영향을 주는 요인을 같이 확인합니다."),
    ("치료 방법은 설명 후 정합니다", "침·약침·봉침·한약·증류한약액 중 무엇을 쓸지 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    ("인공눈물을 넣어도 눈이 계속 건조해요. 왜 그럴까요?",
     ["인공눈물을 넣어도 금방 다시 뻑뻑해진다면 눈물의 양보다 눈물이 눈 표면에 머무는 구조에 문제가 있을 수 있습니다. 눈 표면은 점액층, 수분층, 기름층으로 이루어진 얇은 눈물막으로 덮여 있어서 이 중 한 층만 흐트러져도 눈물이 빨리 증발합니다.",
      "예를 들어 눈꺼풀 가장자리 기름샘(마이봄샘)이 막혀 기름층이 부족하거나, 눈물샘의 분비가 줄었거나, 눈 표면에 미세한 염증이 쌓여 눈물막이 쉽게 깨질 수 있습니다. 인공눈물을 넣는 순간에는 촉촉하지만 원인에 따라 유지되는 시간이 짧을 수 있습니다.",
      "언제 가장 뻑뻑한지, 하루에 인공눈물을 몇 번 넣는지, 화면을 오래 보는지, 바람을 맞으면 눈물이 나는지를 알려 주시면 원인을 가리는 데 도움이 됩니다."],
     "", []),
    ("눈이 건조해지는 원인에는 어떤 것들이 있나요?",
     ["눈물의 양이 줄어드는 경우로는 나이가 들면서, 폐경 전후의 호르몬 변화나 자율신경의 불균형 때문에 눈물샘의 분비 능력이 떨어지는 경우를 생각해 볼 수 있습니다. 눈물이 빨리 마르는 경우로는 마이봄샘이 막혀 눈물의 증발을 막아 주는 기름이 부족한 경우가 있습니다.",
      "건조가 이어지면 눈 표면이 예민해지고 염증이 생겨 눈물막이 더 쉽게 무너지는 악순환이 생기기도 합니다. 여기에 스마트폰과 모니터를 오래 보면서 눈 깜빡임이 줄어드는 것, 건조한 냉난방 바람, 수면 부족이 겹치면 증상이 더 심해질 수 있습니다."],
     "", []),
    ("눈이 건조한데 바람만 맞으면 눈물이 줄줄 나요. 왜 그런가요?",
     ["눈 표면이 건조해지면 눈이 그 자극에 반응해 눈물을 한꺼번에 쏟아내는 경우가 있습니다. 눈이 시리고 뻑뻑한데 바람을 맞으면 눈물이 줄줄 흐르는 것이 이런 경우입니다. 눈물이 많은 것처럼 보이지만 눈 표면에 머무르는 눈물막은 오히려 불안정할 수 있습니다.",
      "눈물이 흐르는 원인이 눈물길이 좁아진 것인지, 눈 표면의 건조에서 오는 것인지에 따라 살펴볼 방향이 달라집니다. 유루증에 대해서는 별도 페이지에서 자세히 설명하고 있습니다."],
     "", []),
    ("한의학에서는 안구건조를 어떻게 보고 치료하나요?",
     ["한의학에서는 눈을 촉촉하게 유지하는 진액이 부족하거나, 눈 주변으로 기혈이 충분히 순환하지 못한 상태로 이해합니다. 눈만 보지 않고 소화와 수면, 피로, 손발의 차고 따뜻한 정도, 여성이라면 월경과 호르몬 변화까지 함께 여쭙습니다.",
      "진찰 결과를 바탕으로 침, 약침, 봉침, 한약, 눈에 넣는 증류한약액 중에서 상태에 맞는 방법을 정합니다. 침·약침·봉침은 눈 주변과 몸의 관련 부위에 시술하고, 한약은 체질과 소화 상태, 복용 중인 약을 확인한 뒤 처방하며, 증류한약액은 눈에 직접 넣어 사용하는 방식입니다. 하나만 쓰기도 하고 여러 가지를 함께 쓰기도 합니다. 봉침은 시술 전에 벌독 반응 검사를 먼저 합니다. 각 방법을 선택하는 이유와 예상되는 반응을 설명드리고, 동의하신 방법부터 시작합니다."],
     "", []),
    ("안과에서 받은 안약을 쓰고 있는데 한의원 진료를 같이 받아도 되나요?",
     ["사용 중인 안약과 이미 받으신 검사 결과, 치료 내용을 알려 주시면 진료에 반영합니다. 함께 진료를 받으실 수 있는지는 진찰 후 말씀드립니다.",
      "진료 때 사용 중인 안약의 이름이나 처방 내용을 사진으로 가져오시면 정확하게 확인할 수 있습니다."],
     "", []),
    ("집에서 눈을 관리하는 방법이 있나요?",
     ["화면을 볼 때는 의식적으로 눈을 자주 깜빡이고, 20~30분마다 잠시 먼 곳을 바라보며 눈을 쉬게 해 주세요. 냉난방 바람이 얼굴과 눈에 직접 닿지 않게 하고, 실내가 너무 건조하다면 가습으로 습도를 조절해 보세요.",
      "눈꺼풀 가장자리를 따뜻하게 찜질하는 방법도 쓰이지만, 눈에 염증이 있거나 통증이 심할 때는 도움이 되지 않을 수 있어 진찰 후 정하시는 것이 좋습니다. 눈을 세게 비비는 습관은 눈 표면을 더 자극하므로 피하세요."],
     "", [("눈이 뻑뻑하고 침침할 때 관리법 (질병관리청 건강정보)", "https://health.kdca.go.kr/healthinfo/biz/health/ntcnInfo/healthSourc/thtimtCntnts/thtimtCntntsView.do?thtimt_cntnts_sn=212")]),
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
    return ('<details class="qa" id="q%d"%s><summary><span class="q">Q</span>%s</summary><div class="a"><span class="aa">A</span><div>%s</div></div></details>'
            % (i + 1, " open" if i == 0 else "", esc(q), body))


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "안구건조 — 인공눈물을 써도 뻑뻑한 이유와 진료 안내 | 부천 지인한의원"
    desc = "인공눈물을 넣어도 눈이 계속 건조한 이유. 눈물막, 마이봄샘, 눈 표면 염증, 생활환경, 침·약침·한약 진료와 집에서의 관리를 부천 지인한의원이 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com/eent/eye/dry-eye/")
    head = head.replace("</style>", "  /* DRY:START */" + bf.CSS + EXTRA_CSS + "  /* DRY:END */\n</style>", 1)
    faq = [(d[0], " ".join(d[1])) for d in QA] + list(GENERAL)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    art = """<article>
  <div class="eyebrow">눈 · 안구건조</div>
  <h1>인공눈물을 넣어도<br><em style="font-style:normal;color:var(--seal)">눈이 계속 건조하다면</em></h1>
  <p class="lead">인공눈물을 하루에도 몇 번씩 넣는데 금방 다시 뻑뻑하고 시리신가요? 눈이 건조한 이유는 눈물의 양뿐 아니라 눈물이 눈 표면에 머무는 구조와 생활환경에도 있습니다. 원인을 나누어 보는 방법과 진료 방법, 집에서의 관리를 정리했습니다.</p>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">안구건조 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <div class="closing"><b>눈이 건조해지는 이유를 먼저 나누어 봅니다.</b><p>궁금한 점은 진료 중에 언제든 물어보세요.</p></div>
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 치료는 의료진과 상담하세요.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <h2>눈 관련 다른 안내</h2>
  <div class="sib"><a href="/eent/eye/dry-eye/" aria-current="page">안구건조</a><a href="/eent/eye/tearing/">유루증</a><a href="/eent/eye/eye-fatigue/">눈 피로</a><a href="/eent/eye/eyelid-twitching/">눈떨림</a><a href="/eent/eye/itchy-eye/">눈 가려움</a></div>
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
