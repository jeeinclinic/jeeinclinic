# -*- coding: utf-8 -*-
"""이상근증후군(/pain/pelvis-hip/piriformis/) 페이지 생성. scripts/ 에서 python3 build_piriformis.py && python3 apply_nav.py
의료법 제56조 제2항 준수: 치료 효과 단정·타 의료기관/타 방법 비교·경험담 없음. 타 기관 글을 옮기지 않고 일반 해부·진료 원칙 중심으로 새로 씀."""
import json, os, re
import build_fees as bf
esc = bf.esc
URL = "/pain/pelvis-hip/piriformis/"
OUT = os.path.join(bf.ROOT, "pain", "pelvis-hip", "piriformis", "index.html")

PLEDGE = [
    ("원인 부위를 먼저 구분합니다", "엉덩이 통증이 이상근에서 오는지, 허리나 천장관절에서 오는 것인지 문진과 진찰로 먼저 가려 봅니다."),
    ("근육 하나만 보지 않습니다", "이상근 주변의 엉덩이 근육, 골반과 고관절의 움직임, 앉고 걷는 습관을 함께 살핍니다."),
    ("치료 방법은 설명 후 정합니다", "침·약침·추나·도침·매선·봉침·한약 중 무엇을 쓸지 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    ("허리와 엉덩이에서 다리까지 당기고 아픈데, 병원에서는 허리만 치료해 주었어요. 허리만의 문제가 아닌 것 같은데 어디가 문제일까요?",
     ["허리에서 엉덩이, 다리까지 이어지는 통증은 허리 하나만의 문제가 아닐 수도 있습니다. 허리 쪽 원인(허리디스크, 척추관협착증)이 가장 먼저 확인할 대상이지만, 허리 영상검사에서 뚜렷한 이상이 없거나 허리 치료 후에도 엉덩이 깊은 곳의 통증이 남는다면 엉덩이 쪽 원인도 함께 살펴볼 필요가 있습니다.",
      "그 가운데 하나가 이상근증후군입니다. 이상근은 엉덩이 깊은 곳의 작은 근육이고, 그 아래로 좌골신경이 지나갑니다. 이 근육이 굳거나 과하게 긴장하면 엉덩이 통증과 함께 허벅지 뒤쪽까지 당기는 느낌이 생길 수 있어 허리 문제와 비슷하게 느껴집니다. 이 밖에 천장관절, 고관절, 엉덩이의 다른 근육도 비슷한 통증을 만들 수 있습니다.",
      "엉덩이 깊은 곳을 눌렀을 때 아픈 위치가 뚜렷한지, 오래 앉아 있을 때 심해지는지, 허리를 움직일 때보다 엉덩이나 다리를 움직일 때 통증이 달라지는지가 단서가 됩니다. 허리와 엉덩이, 골반을 함께 진찰해 보면 어디가 중심인지 가려 볼 수 있습니다."],
     "이상근증후군은 다른 원인을 먼저 가려 본 뒤 판단하는 경우가 많고, 허리와 함께 원인이 되는 경우도 있습니다. 이미 받으신 검사 결과와 치료 내용을 가져오시면 진찰에 도움이 됩니다.", []),
    ("이상근증후군은 어떤 상태인가요?",
     ["이상근은 엉덩이 가장 깊은 곳, 골반 뒤쪽에서 허벅지뼈로 이어지는 작은 근육입니다. 고관절을 안정시키고 다리를 바깥으로 돌리는 데 쓰입니다. 이 근육 바로 아래나 사이로 좌골신경이 지나갑니다.",
      "이상근이 과하게 긴장하거나 굳으면서 엉덩이 깊은 곳이 아프고, 경우에 따라 좌골신경이 자극되어 허벅지 뒤쪽이나 종아리까지 당기거나 저린 상태를 이상근증후군이라고 부릅니다. 오래 앉아 있을 때, 계단을 오를 때, 다리를 꼬고 앉을 때 심해지는 분이 많습니다."],
     "이상근증후군은 허리디스크 같은 다른 원인이 없는지 가려 본 뒤에 판단하는 경우가 많아, 진찰로 원인을 구분하는 것이 먼저입니다.", []),
    ("허리디스크나 좌골신경통과는 어떻게 다른가요?",
     ["엉덩이에서 다리 뒤쪽으로 퍼지는 통증은 허리디스크, 척추관협착증, 천장관절 문제, 이상근증후군 등 여러 원인에서 생길 수 있고 겉으로 나타나는 모습이 비슷합니다. 그래서 '좌골신경통'은 병명이라기보다 신경이 지나는 길을 따라 아픈 증상을 부르는 말에 가깝습니다.",
      "허리를 숙이거나 펼 때 통증이 달라지는지, 엉덩이를 눌렀을 때 아픈 위치가 어디인지, 앉았을 때와 누웠을 때 차이가 있는지를 확인하면 원인을 가리는 데 도움이 됩니다."],
     "통증의 원인에 따라 진료 방향이 달라지므로, 진찰로 원인을 구분하는 것이 먼저입니다.", []),
    ("스트레칭이나 마사지를 해도 자꾸 반복되는 이유가 있나요?",
     ["엉덩이 깊은 곳이 뭉친 느낌이 들면 늘리고 풀어 주고 싶어지지만, 모든 분께 그것만으로 충분하지는 않습니다. 이상근은 원래 고관절을 안정시키는 보조 역할을 하는 작은 근육이어서, 주변의 큰 엉덩이 근육이 힘을 충분히 내지 못하면 이상근이 그 몫까지 버티느라 긴장하는 경우가 있기 때문입니다.",
      "이런 경우에는 굳은 근육을 푸는 것과 함께 엉덩이 근육의 힘과 골반·고관절의 균형, 앉고 서는 습관을 같이 살펴야 합니다. 스트레칭 중에 엉덩이 통증이 심해지거나 다리가 저리면 그 범위까지만 하거나 중단하시고, 아픈 부위를 세게 누르는 것도 피하세요."],
     "통증 정도와 원인에 따라 맞는 관리가 다르므로, 반복되는 통증은 진찰을 받아 보시길 권합니다.", []),
    ("한의학에서는 이상근증후군을 어떻게 보나요?",
     ["한의학에서는 엉덩이와 다리에 걸친 통증을 근육과 힘줄이 굳고 막힌 상태(근비, 筋痺)나 허리에서 다리로 이어지는 통증(요각통, 腰脚痛)의 범주에서 이해합니다. 엉덩이 부위의 대표적인 혈자리인 환도혈이 바로 이상근이 지나는 자리 근처에 있어 예전부터 이 부위 통증에 쓰여 왔습니다.",
      "또한 근육과 힘줄은 간(肝), 뼈와 하체의 힘은 신(腎)과 관련이 깊다고 보아, 통증 부위만이 아니라 전신 체력과 피로, 회복 상태를 함께 묻고 진료 계획에 반영합니다."],
     "한의학적 진단은 증상 부위의 치료와 함께 몸 전체의 상태를 살피는 관점으로, 사람마다 달라질 수 있습니다.", []),
    ("진료는 어떻게 진행되나요?",
     ["먼저 통증이 언제 시작됐는지, 어떤 자세에서 심해지는지, 다리까지 저리거나 당기는지, 허리 통증이나 사고·운동 이력이 있는지 여쭙습니다. 이어서 엉덩이와 허리, 골반 부위를 만져 보고 앉고 서고 걷는 모습, 고관절을 움직일 때의 통증을 확인합니다.",
      "진찰 결과에 따라 침, 약침, 추나, 도침, 매선, 봉침 중에서 환자분의 상태에 맞는 방법을 정하고, 몸의 회복력을 돕기 위해 한약을 함께 상담하기도 합니다. 하나만 쓰기도 하고 여러 가지를 함께 쓰기도 하며, 진행하면서 경과를 보고 조정합니다. 필요하면 영상검사가 가능한 병원 진료를 안내합니다."],
     "봉침은 벌독 반응 검사를 먼저 하고, 벌독 알레르기나 과거 이상 반응이 있으면 미리 알려 주셔야 합니다. 각 치료의 비용은 비용안내 페이지에서 확인하실 수 있으며, 어떤 치료를 받을지는 설명을 듣고 직접 선택하시면 됩니다.", []),
    ("집에서 할 수 있는 관리가 있나요?",
     ["오래 앉아 있을 때는 30~60분마다 일어나 걸어 주세요. 뒷주머니의 지갑이나 휴대폰은 빼고 앉고, 다리를 꼬거나 한쪽으로 체중을 싣고 앉는 자세를 줄이세요. 딱딱한 의자에서는 방석을 써서 엉덩이에 실리는 압력을 나누는 것도 도움이 됩니다.",
      "따뜻한 찜질로 엉덩이를 이완시키는 정도는 괜찮지만, 폼롤러나 공으로 아픈 부위를 세게 누르거나 반동을 주어 늘리는 것은 오히려 자극이 될 수 있습니다. 운동은 통증이 심하지 않은 범위에서 천천히 시작하시고, 저림이 느껴지면 멈추세요."],
     "생활 관리는 진료를 대신하는 것이 아니라 불편을 줄이는 데 도움이 되는 기본 수칙입니다.", []),
]

GENERAL = [
    ("진료를 받으면 통증이 없어지나요?",
     "원인과 상태에 따라 경과가 다르고 결과를 미리 약속드릴 수는 없습니다. 진찰 후 통증의 원인으로 보이는 부분과 진료 방향, 예상 치료 횟수와 비용을 설명드리고 경과를 보며 조정합니다."),
    ("진료 예약은 어떻게 하나요?",
     "전화, 카카오톡 문의, 네이버 예약으로 가능합니다. 진료시간은 평일 9시 30분~20시 30분, 토요일 9시~15시입니다."),
]

EXTRA_CSS = ".memo a{color:var(--pine);text-decoration:underline;text-underline-offset:2px}\n"


def block(i, d):
    q, paras, note, _ = d
    body = "".join("<p>%s</p>" % esc(p) for p in paras) + '<p class="memo"><b>알아두실 점</b> · %s</p>' % esc(note)
    return ('<details class="qa" id="q%d"%s><summary><span class="q">Q</span>%s</summary><div class="a"><span class="aa">A</span><div>%s</div></div></details>'
            % (i + 1, " open" if i == 0 else "", esc(q), body))


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "이상근증후군 — 엉덩이 깊은 통증의 원인과 진료 안내 | 부천 지인한의원"
    desc = "엉덩이 깊은 곳이 아프고 다리가 당기는 이상근증후군. 좌골신경통·허리디스크와의 구분, 스트레칭해도 반복되는 이유, 진료 방법과 생활 관리를 부천 지인한의원이 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com" + URL)
    head = head.replace("</style>", "  /* PIRI:START */" + bf.CSS + EXTRA_CSS + "  /* PIRI:END */\n</style>", 1)
    faq = [(d[0], " ".join(d[1])) for d in QA] + list(GENERAL)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    sib = "".join('<a href="/pain/pelvis-hip/%s/"%s>%s</a>' % (s, ' aria-current="page"' if s == "piriformis" else "", n) for n, s in
                  [("천장관절증후군", "si-joint"), ("이상근증후군", "piriformis"), ("꼬리뼈통증", "coccydynia"),
                   ("산후골반통", "postpartum-pelvic-pain"), ("고관절충돌증후군", "hip-impingement"), ("골반틀어짐", "pelvic-misalignment")])
    art = """<article>
  <div class="eyebrow">골반·고관절 · 이상근증후군</div>
  <h1>엉덩이 깊은 곳이 아프고<br><em style="font-style:normal;color:var(--seal)">다리까지 당긴다면</em></h1>
  <p class="lead">오래 앉아 있거나 계단을 오를 때 엉덩이 깊은 곳이 아프고 다리 뒤쪽이 당기는 분이 많습니다. 이상근증후군이 어떤 상태인지, 허리디스크와는 어떻게 구분하는지, 진료와 생활 관리는 어떻게 하는지 정리했습니다.</p>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">이상근증후군 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <div class="closing"><b>통증의 원인 부위를 먼저 구분합니다.</b><p>궁금한 점은 진료 중에 언제든 물어보세요.</p></div>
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
