# -*- coding: utf-8 -*-
"""천장관절증후군(/pain/pelvis-hip/si-joint/) 페이지 생성. scripts/ 에서 python3 build_sijoint.py && python3 apply_nav.py
의료법 제56조 제2항 준수: 치료 효과 단정·타 의료기관/타 방법 비교·경험담 없음. 타 기관 글을 옮기지 않고 일반 해부·진료 원칙 중심으로 새로 씀."""
import json, os, re
import build_fees as bf
esc = bf.esc
URL = "/pain/pelvis-hip/si-joint/"
OUT = os.path.join(bf.ROOT, "pain", "pelvis-hip", "si-joint", "index.html")

PLEDGE = [
    ("원인 부위를 먼저 구분합니다", "엉치 통증이 천장관절에서 오는지, 허리나 이상근에서 오는지 문진과 진찰로 먼저 가려 봅니다."),
    ("생활 습관까지 함께 봅니다", "출산 이력, 오래 앉는 습관, 다리 꼬기와 짝다리 같은 자세가 골반 균형에 주는 영향을 같이 살핍니다."),
    ("치료 방법은 설명 후 정합니다", "침·추나·약침·한약 중 무엇을 쓸지 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    ("앉았다가 일어날 때 허리랑 엉치가 아파요. 왜 그럴까요?",
     ["앉았다 일어설 때 허리 아래와 엉치뼈 옆이 아프다면 천장관절증후군 가능성을 생각해 볼 수 있습니다. 천장관절은 척추 맨 아래 천골과 골반뼈가 만나는 관절로, 앉았다 일어설 때처럼 체중이 한쪽으로 실리는 순간 부담을 받기 쉽습니다. 이 관절 주변이 불안정하거나 근육 균형이 깨져 있으면 시큰하게 아플 수 있습니다.",
      "같은 증상이라도 허리디스크, 허리 근육·인대의 긴장, 이상근 같은 엉덩이 깊은 근육, 고관절 주변 문제일 수 있어서 함께 살펴봅니다.",
      "아픈 위치가 정확히 어디인지, 앉아 있다 일어설 때만 아픈지 걷거나 누울 때도 아픈지, 다리로 뻗는지에 따라 의심되는 원인이 달라집니다. 정확한 원인은 문진과 촉진, 동작 검사로 구분하게 됩니다."],
     "언제, 어느 자세에서 아픈지 메모해 오시면 진찰에 도움이 됩니다.", []),
    ("천장관절증후군은 어떤 상태인가요?",
     ["천장관절은 척추 맨 아래의 천골(엉치뼈)과 골반뼈(장골)가 만나는 관절입니다. 움직이는 폭은 아주 작지만 상체 무게를 다리로 전달하고, 걷거나 앉을 때 생기는 충격을 나누는 역할을 합니다.",
      "이 관절은 강한 인대로 단단히 고정되어 있는데, 인대가 느슨해지거나 주변 근육의 균형이 깨지면 관절이 미세하게 불안정해지면서 염증과 통증이 생길 수 있습니다. 이런 상태를 천장관절증후군이라고 부릅니다. 엉치뼈 옆이나 엉덩이 위쪽이 시큰하거나 한쪽 엉덩이가 무겁게 당기는 느낌으로 나타납니다."],
     "천장관절증후군은 허리디스크나 이상근증후군과 증상이 겹쳐서, 진찰로 원인을 구분하는 것이 먼저입니다.", []),
    ("허리 MRI에서는 이상이 없다는데 엉치 통증이 계속돼요. 왜 그럴까요?",
     ["앉았다 일어날 때 엉치뼈 옆이 시큰하고, 오래 앉아 있으면 한쪽 엉덩이가 무겁게 당기는데 허리 MRI나 CT에서 디스크 소견이 뚜렷하지 않은 경우가 있습니다. 허리 영상에서 뚜렷한 이상이 없다고 해서 통증이 없는 것은 아니고, 통증의 원인이 허리 바깥에 있을 수 있다는 뜻입니다.",
      "그런 경우에 천장관절, 이상근 같은 엉덩이 깊은 곳의 근육, 고관절 주변도 함께 살펴볼 필요가 있습니다. 이 부위는 영상검사로 모두 확인되지 않는 경우가 많아서, 만져 보고 특정 동작을 시켜 통증이 재현되는지 보는 진찰이 중요합니다."],
     "이미 받으신 영상검사 결과와 치료 내용을 가져오시면 진찰에 도움이 됩니다.", []),
    ("허리디스크, 이상근증후군과는 어떻게 구분하나요?",
     ["세 가지 모두 허리 아래에서 엉덩이, 다리로 이어지는 통증이라 스스로 구분하기 어렵습니다. 대체로 허리디스크는 신경이 눌려 다리 아래쪽, 심하면 발끝까지 저리듯 뻗어 나가는 양상이 특징입니다.",
      "이상근증후군은 엉덩이 깊은 곳에서 시작해 앉아 있을 때 심해지고 다리 뒤쪽으로 저림이 이어지는 경우가 많습니다. 천장관절증후군은 통증이 엉치뼈 옆 한 지점에 머물고, 뻗더라도 무릎 위쪽까지인 경우가 많으며, 저림보다는 시큰거리거나 콕콕 찌르는 느낌에 가깝습니다. 계단을 오르거나 양말을 신을 때처럼 한쪽 다리에만 체중을 실을 때 통증이 뚜렷해지는지도 단서가 됩니다."],
     "이런 차이는 참고일 뿐이며 정확한 구분에는 촉진과 유발검사가 필요합니다. 이상근증후군은 별도 페이지에서 자세히 설명하고 있습니다.", []),
    ("왜 천장관절에 문제가 생기나요?",
     ["크게 두 가지 경로로 나누어 봅니다. 하나는 출산 후입니다. 임신 중에는 릴랙신 같은 호르몬의 영향으로 골반 인대가 느슨해지는데, 출산 후 이 상태가 회복되는 동안 아기를 한쪽 팔이나 한쪽 허리로 안거나 수유할 때 골반을 한쪽으로 틀어 앉는 습관이 반복되면 천장관절에 비대칭적인 부담이 쌓일 수 있습니다.",
      "다른 하나는 특별한 계기 없이 서서히 생기는 생활습관형입니다. 오래 앉아 있거나 다리를 꼬고 짝다리로 서는 습관이 이어지면 골반 좌우의 근육 긴장도가 달라지고, 한쪽으로만 하중이 실려 관절 주변이 불안정해질 수 있습니다. 두 경우 모두 천장관절 주변 근육과 인대의 좌우 균형이 깨진다는 점은 같지만, 출산 후처럼 분명한 계기가 있는 경우와 누적된 자세 문제는 진료 접근을 달리합니다."],
     "개인마다 원인이 다르므로 출산 시기, 일하는 자세, 평소 습관을 진료 때 알려 주시면 원인을 가리는 데 도움이 됩니다.", []),
    ("한의학에서는 어떻게 보고 치료하나요?",
     ["한의학에서는 골반 주변의 기혈 순환이 정체되고 좌우 균형이 흐트러진 상태로 이해합니다. 진찰 결과에 따라 침, 약침, 추나요법으로 골반의 정렬과 긴장한 근육을 살피고, 천골 주변의 혈자리(상료, 차료 등)와 눌렀을 때 아픈 자리(아시혈)를 활용합니다.",
      "출산 후 회복 중인 분은 통증 부위만이 아니라 전신 회복 상태를 함께 보고, 필요하면 한약을 상담합니다. 하나만 쓰기도 하고 여러 가지를 함께 쓰기도 하며, 진행하면서 경과를 보고 조정합니다."],
     "봉침을 쓰는 경우에는 벌독 반응 검사를 먼저 하고, 알레르기나 과거 이상 반응이 있으면 미리 알려 주셔야 합니다. 각 치료의 비용은 비용안내 페이지에서 확인하실 수 있습니다.", []),
    ("집에서 할 수 있는 관리가 있나요?",
     ["치료와 함께 일상 자세를 바꾸는 것이 중요합니다. 다리를 꼬고 앉거나 한쪽 다리에만 체중을 싣고 서는 습관을 줄이고, 오래 앉아 있을 때는 30~60분마다 일어나 걸어 주세요. 아기를 안을 때는 한쪽만 고집하지 말고 좌우를 번갈아 안아 주세요.",
      "통증이 있을 때 아픈 부위를 세게 누르거나 반동을 주어 늘리는 것은 오히려 자극이 될 수 있습니다. 운동은 통증이 심하지 않은 범위에서 천천히 하시고, 아프거나 저림이 심해지면 멈추세요."],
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
    title = "천장관절증후군 — 엉치 통증의 원인과 진료 안내 | 부천 지인한의원"
    desc = "허리 MRI에서 이상이 없는데 엉치뼈 옆이 시큰한 천장관절증후군. 허리디스크·이상근증후군과의 구분, 산후와 생활습관형 원인, 진료 방법과 생활 관리를 부천 지인한의원이 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com" + URL)
    head = head.replace("</style>", "  /* SIJ:START */" + bf.CSS + EXTRA_CSS + "  /* SIJ:END */\n</style>", 1)
    faq = [(d[0], " ".join(d[1])) for d in QA] + list(GENERAL)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    sib = "".join('<a href="/pain/pelvis-hip/%s/"%s>%s</a>' % (s, ' aria-current="page"' if s == "si-joint" else "", n) for n, s in
                  [("천장관절증후군", "si-joint"), ("이상근증후군", "piriformis"), ("꼬리뼈통증", "coccydynia"),
                   ("산후골반통", "postpartum-pelvic-pain"), ("고관절충돌증후군", "hip-impingement"), ("골반틀어짐", "pelvic-misalignment")])
    art = """<article>
  <div class="eyebrow">골반·고관절 · 천장관절증후군</div>
  <h1>MRI는 정상인데<br><em style="font-style:normal;color:var(--seal)">엉치가 계속 아프다면</em></h1>
  <p class="lead">앉았다 일어날 때 엉치뼈 옆이 시큰하고 한쪽 엉덩이가 무겁게 당기는데, 허리 검사에서는 뚜렷한 이상이 없다고 들으셨나요? 천장관절증후군이 어떤 상태인지, 허리디스크·이상근증후군과 어떻게 구분하는지, 진료와 생활 관리는 어떻게 하는지 정리했습니다.</p>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">천장관절증후군 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <div class="closing"><b>엉치 통증의 원인 부위를 먼저 구분합니다.</b><p>궁금한 점은 진료 중에 언제든 물어보세요.</p></div>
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
