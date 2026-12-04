# -*- coding: utf-8 -*-
"""꼬리뼈통증(/pain/pelvis-hip/coccydynia/) 페이지 생성. scripts/ 에서 python3 build_coccydynia.py && python3 apply_nav.py
의료법 제56조 제2항 준수: 치료 효과 단정·타 의료기관/타 방법 비교·경험담 없음. 타 기관 글을 옮기지 않고 일반 해부·진료 원칙 중심으로 새로 씀."""
import json, os, re
import build_fees as bf
esc = bf.esc
URL = "/pain/pelvis-hip/coccydynia/"
OUT = os.path.join(bf.ROOT, "pain", "pelvis-hip", "coccydynia", "index.html")

PLEDGE = [
    ("시작 시점과 앉는 자세부터 듣습니다", "언제부터 아팠는지, 앉을 때와 일어설 때 중 언제 더 심한지를 먼저 여쭙니다."),
    ("허리·골반·엉덩이까지 함께 봅니다", "꼬리뼈 하나만 보지 않고 허리 아래에서 골반, 엉덩이로 이어지는 움직임을 확인합니다."),
    ("치료 방법은 설명 후 정합니다", "침·약침·추나·한약 중 무엇을 쓸지 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    ("의자에 앉기만 하면 꼬리뼈가 찌르듯 아파요. 넘어진 적도 없는데 왜 그럴까요?",
     ["넘어진 적이 없어도 앉을 때 체중이 꼬리뼈 쪽으로 쏠리거나 주변 근육이 굳어 있으면 통증이 생길 수 있습니다. 꼬리뼈는 척추 맨 아래, 엉덩이 사이 깊은 곳에서 골반 근육·인대와 이어져 있어서 뼈 하나의 문제가 아닌 경우가 적지 않습니다.",
      "오래 앉는 습관, 한쪽으로 기대어 앉는 자세, 딱딱한 의자처럼 앉는 환경이 영향을 줄 수 있습니다. 그래서 앉아 있는 시간뿐 아니라 의자의 단단함과 체중이 실리는 방향도 같이 여쭙습니다.",
      "언제부터 아팠는지, 앉을 때와 일어설 때 중 언제 더 아픈지를 알려 주시면 원인을 가리는 단서가 됩니다."],
     "", []),
    ("꼬리뼈만 아픈데 허리나 골반도 살펴봐야 하나요?",
     ["꼬리뼈 주변에는 여러 근육과 인대가 붙어 있고, 위로는 천골과 이어지는 관절이 있습니다. 그래서 아픈 곳만 보기보다 허리 아래에서 골반, 엉덩이로 이어지는 움직임을 함께 확인하는 것이 필요합니다.",
      "오래 앉는 자세나 한쪽에 기대는 습관, 반복되는 동작이 이 부위에 부담을 줄 수 있습니다. 다만 모든 꼬리뼈 통증이 골반 균형 때문은 아니어서, 좌우 균형만으로 원인을 단정하지는 않고 움직일 때 어느 조직에 부담이 가는지를 봅니다."],
     "", []),
    ("출산이나 엉덩방아를 찧은 일과도 관련이 있나요?",
     ["상황에 따라 관련성을 확인할 수 있습니다. 출산 과정에서 골반과 주변 조직에 가해진 힘이 통증으로 이어지기도 하고, 넘어지거나 엉덩방아를 찧은 뒤 불편이 남기도 합니다.",
      "특별한 외상이 없는데도 아픈 경우가 있어서 오래 앉는 생활, 체형의 변화, 주변 근육의 긴장 같은 다른 요인도 함께 살핍니다."],
     "", []),
    ("만져 보면 꼬리뼈가 튀어나온 것 같아요. 뼈에 문제가 있는 걸까요?",
     ["꼬리뼈가 튀어나와 만져지는 것은 체형이나 피하지방의 두께에 따라 뼈가 상대적으로 잘 만져져서일 수도 있습니다. 손으로 만져지는 모양만으로 이상 여부를 판단하지는 않습니다.",
      "진찰에서는 눌렀을 때 아픈 위치, 통증이 시작된 시점, 외상 여부를 확인하고 허리와 골반의 움직임, 좌우 균형, 저림 같은 신경 증상도 함께 봅니다."],
     "", []),
    ("방석만 쓰면 괜찮아질까요?",
     ["방석은 앉을 때 꼬리뼈 아래에 몰리는 압력을 줄이는 데 도움이 될 수 있습니다. 다만 방석이 계속되는 통증의 원인까지 해결해 주는 것은 아니어서, 앉는 시간을 줄이고 한 자세를 오래 유지하지 않는 것도 함께 필요합니다.",
      "의자의 높이와 앉는 자세를 점검해 보시고, 아픈 곳을 직접 세게 누르거나 강한 스트레칭을 반복하는 것은 자극이 될 수 있어 피하시길 권합니다."],
     "", []),
    ("한의원에서는 어떻게 보고 치료하나요?",
     ["한의학에서는 꼬리뼈 주변의 기혈 순환과 엉덩이·허리 근육의 긴장을 함께 살핍니다. 꼬리뼈에 직접 자극을 주기보다 천골 주변과 엉덩이 근육의 긴장, 골반의 움직임을 중심으로 진찰합니다.",
      "진찰 결과에 따라 침과 약침으로 주변 근육의 긴장을 살피고, 필요하면 추나요법으로 허리와 골반의 움직임을 맞춥니다. 오래 앉는 생활이 이어지거나 기력이 떨어진 경우에는 한약을 상담합니다. 각 방법을 선택하는 이유와 예상되는 반응을 설명드리고, 동의하신 방법부터 시작합니다."],
     "", []),
]

GENERAL = [
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

EXTRA_CSS = ".memo a{color:var(--pine);text-decoration:underline;text-underline-offset:2px}\n"


def block(i, d):
    q, paras, note, _ = d
    body = "".join("<p>%s</p>" % esc(p) for p in paras)
    return ('<details class="qa" id="q%d"%s><summary><span class="q">Q</span>%s</summary><div class="a"><span class="aa">A</span><div>%s</div></div></details>'
            % (i + 1, " open" if i == 0 else "", esc(q), body))


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "꼬리뼈 통증 — 앉을 때 아픈 이유와 진료 안내 | 부천 지인한의원"
    desc = "앉기만 하면 꼬리뼈가 아픈 이유. 오래 앉는 자세, 허리·골반의 움직임, 출산이나 엉덩방아의 영향과 침·약침·추나·한약 진료를 부천 지인한의원이 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com" + URL)
    head = head.replace("</style>", "  /* COC:START */" + bf.CSS + EXTRA_CSS + "  /* COC:END */\n</style>", 1)
    faq = [(d[0], " ".join(d[1])) for d in QA] + list(GENERAL)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    sib = "".join('<a href="/pain/pelvis-hip/%s/"%s>%s</a>' % (s, ' aria-current="page"' if s == "coccydynia" else "", n) for n, s in
                  [("천장관절증후군", "si-joint"), ("이상근증후군", "piriformis"), ("꼬리뼈통증", "coccydynia"),
                   ("산후골반통", "postpartum-pelvic-pain"), ("고관절충돌증후군", "hip-impingement"), ("골반틀어짐", "pelvic-misalignment")])
    art = """<article>
  <div class="eyebrow">골반·고관절 · 꼬리뼈통증</div>
  <h1>앉기만 하면<br><em style="font-style:normal;color:var(--seal)">꼬리뼈가 아프다면</em></h1>
  <p class="lead">의자에 앉으면 꼬리뼈가 찌르듯 아픈데 넘어진 기억은 없으신가요? 꼬리뼈 통증은 뼈 하나의 문제가 아니라 자세와 주변 근육, 허리·골반의 움직임이 함께 영향을 주는 경우가 많습니다. 원인과 진료 방법을 정리했습니다.</p>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">꼬리뼈 통증 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <div class="closing"><b>아픈 위치와 앉는 자세를 먼저 확인합니다.</b><p>궁금한 점은 진료 중에 언제든 물어보세요.</p></div>
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 치료는 의료진과 상담하세요. 치료 비용은 <a href="/clinic/fees/">비용안내</a>에서 확인하실 수 있습니다.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <h2>골반·고관절 다른 안내</h2>
  <div class="sib">%s</div>
</article>""" % (pledge, qa, gen, sib)
    rest = src[he + len("</head>"):]
    a0, a1 = rest.index("<article>"), rest.index("</article>") + len("</article>")
    page = head + "</head>" + rest[:a0] + art + rest[a1:]
    page = page.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(ld, ensure_ascii=False), 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    print("written", OUT)

if __name__ == "__main__":
    build()
