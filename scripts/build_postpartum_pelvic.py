# -*- coding: utf-8 -*-
"""산후골반통(/pain/pelvis-hip/postpartum-pelvic-pain/) 페이지 생성. scripts/ 에서 python3 build_postpartum_pelvic.py && python3 apply_nav.py
의료법 제56조 제2항 준수: 치료 효과 단정·타 의료기관/타 방법 비교·경험담 없음. 타 기관 글을 옮기지 않고 일반 해부·진료 원칙 중심으로 새로 씀."""
import json, os, re
import build_fees as bf
esc = bf.esc
URL = "/pain/pelvis-hip/postpartum-pelvic-pain/"
OUT = os.path.join(bf.ROOT, "pain", "pelvis-hip", "postpartum-pelvic-pain", "index.html")

PLEDGE = [
    ("아픈 동작부터 듣습니다", "돌아눕기, 한쪽 다리로 서기, 아기 안고 걷기 중 어느 동작에서 멈추는지를 먼저 여쭙니다."),
    ("상처와 수유 상태를 함께 봅니다", "회음부·제왕절개 상처, 수유 여부, 복용 중인 약을 확인한 뒤 치료 범위를 정합니다."),
    ("치료 방법은 설명 후 정합니다", "침·약침·추나·한약·뜸 중 무엇을 쓸지 진찰 후 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    ("출산 후 침대에서 돌아눕거나 한쪽 다리로 바지를 입을 때 골반이 찌릿해요. 왜 그럴까요?",
     ["이런 동작에서 골반 앞쪽(치골)이나 엉치뼈 주변이 아프다면 산후 골반대 통증 가능성을 생각해 볼 수 있습니다. 임신과 출산을 거치며 골반 인대와 주변 근육이 달라진 상태에서, 몸을 돌리거나 한쪽 다리에 체중이 실리는 순간 그 부위에 부담이 몰릴 수 있습니다.",
      "다만 같은 증상이라도 골반이 벌어진 채 굳었다고 단정할 수는 없습니다. 허리와 고관절, 회음부나 제왕절개 상처, 골반 바닥 근육(골반저)에서 오는 불편도 함께 살펴봅니다.",
      "정확한 부위 이름을 모르셔도 괜찮습니다. 돌아눕기, 계단 오르기, 아기 안고 걷기 중 어느 동작에서 멈추게 되는지를 알려 주시면 진찰의 단서가 됩니다."],
     "", []),
    ("통증이 나타나는 부위와 동작은 어떻게 다른가요?",
     ["치골 앞이 찌릿한 통증은 돌아눕거나 다리를 모아 일어날 때 두드러지는 경우가 많습니다. 엉치 한쪽이나 양쪽이 깊게 쑤시는 통증은 걸을 때, 특히 한쪽 다리로 서는 동작에서 커지곤 합니다.",
      "오래 앉거나 수유할 때 회음부와 골반 바닥이 묵직하다면 골반저와 상처 주변 불편을 먼저 살피고, 제왕절개 부위가 당겨 몸을 곧게 펴기 어렵다면 복벽 쪽을 같이 봅니다. 아픈 곳이 달라지면 확인해야 할 곳도 달라지기 때문에 위치와 동작을 나누어 여쭙습니다."],
     "", []),
    ("골반이 틀어지거나 벌어진 채 돌아오지 않아서 아픈 건가요?",
     ["골반이 아프다는 이유만으로 뼈가 벌어진 채 굳었다고 판단하지는 않습니다. 골반 앞뒤의 관절과 인대, 그 주변 근육이 서로 지탱하는 균형이 깨졌을 때도 비슷한 통증이 생기기 때문입니다.",
      "걸음걸이와 허리·고관절의 움직임, 눌렀을 때의 반응을 보고 판단하며, 치골결합이 심하게 벌어진 것이 의심될 때는 영상검사를 권해 드릴 수 있습니다. 이미 받으신 검사나 재활 내용이 있다면 가져오시면 현재 움직임과 맞춰 살펴봅니다."],
     "", []),
    ("한의학에서는 어떻게 보고 치료하나요?",
     ["한의학에서는 출산 과정에서 소모된 기혈과 골반 주변의 순환 상태, 허리·엉덩이 근육의 긴장을 함께 봅니다. 출혈과 오로, 식사와 소화, 수면과 피로, 아랫배와 손발의 차고 따뜻한 정도도 같이 여쭙니다.",
      "진찰 결과에 따라 허리와 엉덩이 근육의 긴장에는 침을 쓰고, 필요하면 약침과 추나요법을 고려합니다. 기력과 소화가 떨어진 상태라면 한약을, 아랫배나 허리가 찬 경우에는 뜸을 상담합니다. 약침과 한약은 수유 여부와 복용 중인 약, 알레르기를 확인한 뒤에 정하고, 뜸은 상처와 피부 감각을 먼저 살핍니다.",
      "각 방법을 선택하는 이유와 예상되는 반응을 설명드리고, 동의하신 방법부터 시작합니다."],
     "", []),
    ("수유 중에도 치료를 받을 수 있나요?",
     ["수유 중이라는 사실을 알려 주시면 그에 맞춰 치료 방법을 정합니다. 침이나 추나는 수유 여부와 상처 상태를 확인하고 부위와 강도를 조절하며, 약침과 한약은 성분과 복용 중인 약을 확인한 뒤에 결정합니다.",
      "진료 전에 수유 횟수, 복용 중인 약, 최근의 열감이나 출혈 변화를 정리해 오시면 상담이 수월합니다."],
     "", []),
    ("누워 있기가 힘든데 치료받을 수 있을까요?",
     ["오래 누우면 회음부가 눌리거나 제왕절개 부위가 당기는 분이 많습니다. 불편한 자세를 말씀해 주시면 골반과 다리를 받쳐 편한 자세로 바꾸어 진행하고, 치료 중 뜨겁거나 어지럽거나 불편함이 생기면 바로 알려 주시면 멈추거나 조절합니다."],
     "", []),
    ("집에서는 어떻게 움직이는 것이 좋을까요?",
     ["돌아누울 때는 무릎 사이에 쿠션을 끼우고 다리를 함께 움직이면 골반 앞쪽의 부담을 줄이는 데 도움이 될 수 있습니다. 아기를 안을 때는 한쪽으로만 안지 않고 좌우를 번갈아 안으며, 한쪽 다리에 체중을 싣는 동작은 앉아서 하는 방법을 찾아보세요.",
      "통증이 심해지는 동작을 반복해서 참으며 하기보다, 어떤 동작이 힘든지 기록해 두었다가 진료 때 알려 주세요. 지지대나 운동은 개인 상태에 따라 맞는 방법이 달라서 진찰 후 안내해 드립니다."],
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
    title = "산후골반통 — 돌아눕거나 첫걸음에 골반이 아플 때 | 부천 지인한의원"
    desc = "출산 후 돌아눕거나 한쪽 다리로 설 때 치골과 엉치가 아픈 산후골반통. 아픈 부위와 동작, 상처·수유 상태 확인, 침·약침·추나·한약 진료를 부천 지인한의원이 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com" + URL)
    head = head.replace("</style>", "  /* PPP:START */" + bf.CSS + EXTRA_CSS + "  /* PPP:END */\n</style>", 1)
    faq = [(d[0], " ".join(d[1])) for d in QA] + list(GENERAL)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    sib = "".join('<a href="/pain/pelvis-hip/%s/"%s>%s</a>' % (s, ' aria-current="page"' if s == "postpartum-pelvic-pain" else "", n) for n, s in
                  [("천장관절증후군", "si-joint"), ("이상근증후군", "piriformis"), ("꼬리뼈통증", "coccydynia"),
                   ("산후골반통", "postpartum-pelvic-pain"), ("고관절충돌증후군", "hip-impingement"), ("골반틀어짐", "pelvic-misalignment")])
    art = """<article>
  <div class="eyebrow">골반·고관절 · 산후골반통</div>
  <h1>돌아눕거나 첫걸음에<br><em style="font-style:normal;color:var(--seal)">골반이 찌릿하다면</em></h1>
  <p class="lead">출산 후 침대에서 돌아눕거나 한쪽 다리로 바지를 입을 때, 아기를 안고 첫발을 디딜 때 치골이나 엉치가 아프신가요? 어떤 동작에서 아픈지에 따라 살펴볼 곳이 달라집니다. 산후골반통의 원인과 진료 방법을 정리했습니다.</p>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">산후골반통 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <div class="closing"><b>아픈 동작과 부위를 먼저 확인합니다.</b><p>궁금한 점은 진료 중에 언제든 물어보세요.</p></div>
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
