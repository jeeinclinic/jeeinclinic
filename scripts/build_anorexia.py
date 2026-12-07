# -*- coding: utf-8 -*-
"""거식증(/diet/anorexia/) 페이지 생성. python3 scripts/build_anorexia.py && python3 scripts/apply_nav.py (scripts/에서)
의료법 제56조 제2항 준수: 치료 효과 단정 없음. 2026-12-07 원셈 요청: 정신건강의학과 권유·위기상담전화·다이어트 한약 미처방 문구 제외, 다이어트환 버튼 노출."""
import json, os, re
import build_fees as bf
esc = bf.esc
OUT = os.path.join(bf.ROOT, "diet", "anorexia", "index.html")

PLEDGE = [
    ("마음과 몸을 함께 봅니다", "먹는 것에 대한 두려움과 불안, 그리고 소화 불편·손발이 찬 증상·잠·생리 불순처럼 식사 제한과 함께 나타나는 몸의 변화를 문진과 진찰로 함께 살펴봅니다."),
    ("원장이 직접 상담합니다", "지금의 식사와 체중 변화, 생활, 걱정되는 점을 충분히 듣고 이은혜 원장이 직접 상담합니다."),
    ("치료 방법은 설명 후 정합니다", "한약·침 등 어떤 방법을 쓸지 진찰 후 이유와 예상되는 반응을 설명드리고, 동의하신 뒤에 진행합니다."),
]

QA = [
    ("거식증은 식욕이 없어지는 병인가요?",
     ["이름 때문에 그렇게 오해하기 쉽지만 꼭 그렇지는 않습니다. 거식증의 의학적 이름은 신경성 식욕부진증(Anorexia Nervosa)으로, 몸에 필요한 만큼 먹지 못하게 식사를 계속 제한하고, 살이 찌는 것을 강하게 두려워하며, 자신의 체중과 체형을 실제와 다르게 느끼는 것이 주된 특징입니다.",
      "실제로는 배가 고픈데도 살이 찔까 봐 먹지 못하는 경우가 많습니다. 주변에서 말랐다고 걱정해도 본인은 아직 살이 쪘다고 느끼기도 합니다. 단순히 다이어트를 심하게 하는 것과는 다른, 마음과 몸이 함께 관련된 질환입니다."],
     "", []),
    ("체중이 정상이면 거식증이 아닌가요?",
     ["체중만으로는 판단할 수 없습니다. 마른 체형이 아니어도 식사를 심하게 제한하고 체중이 빠르게 줄고 있다면 평가가 필요합니다. 이런 경우에는 비전형 신경성 식욕부진증 같은 다른 진단 가능성도 함께 살펴봅니다.",
      "성장기 청소년은 체중이 줄지 않더라도 키와 체중이 자라야 할 만큼 늘지 않는 것만으로도 신호가 될 수 있어, 성장과 발달을 고려한 평가가 중요합니다."],
     "", []),
    ("어떤 변화가 보이면 거식증을 의심해 봐야 하나요?",
     ["식사에서는 먹는 양이 눈에 띄게 줄고, 특정 음식을 지나치게 피하며, 가족이나 친구와 함께 먹는 자리를 부담스러워하고, 먹고 나면 불안해하거나 죄책감을 느끼는 변화가 나타날 수 있습니다.",
      "생각과 감정에서는 하루 종일 음식과 체중을 생각하거나, 체중계 숫자에 따라 기분이 크게 달라지거나, 식사 계획이 바뀌면 심하게 불안해하거나, 주변의 걱정을 받아들이기 어려워하는 모습이 보일 수 있습니다.",
      "몸에서는 쉽게 지치고, 남들보다 추위를 많이 타고, 어지럽거나 집중이 잘 안 되며, 변비와 더부룩함이 생기고, 생리가 불규칙해지거나 멈추기도 합니다.",
      "이 중 몇 가지가 있다고 모두 거식증은 아닙니다. 다만 식사 제한과 체중에 대한 두려움이 반복된다면 원인을 확인해 보는 것이 좋습니다."],
     "", []),
    ("거식증은 왜 생기나요? 의지가 약해서인가요?",
     ["아닙니다. 거식증은 한 가지 원인으로 생기지 않습니다. 타고난 취약성과 식욕·불안 조절에 관여하는 생물학적 요인, 완벽주의나 불안·낮은 자존감 같은 심리적 특성, 외모와 체중을 평가하는 환경, 학업이나 인간관계의 스트레스와 생활 변화가 함께 작용할 수 있습니다.",
      "그래서 본인의 의지 부족이나 부모의 잘못으로 단정할 수 없습니다. 이런 성향이 있다고 반드시 거식증이 생기는 것도 아닙니다."],
     "", []),
    ("거식증이 몸에는 어떤 영향을 주나요?",
     ["영양과 에너지가 오래 부족하면 맥박과 혈압이 떨어지고, 어지럼과 실신이 생길 수 있습니다. 탈수나 전해질 이상은 심장에 위험한 영향을 줄 수 있고, 뼈가 약해지며, 청소년은 성장과 사춘기 발달에 문제가 생길 수 있습니다. 피로, 집중력 저하, 우울감과 불안이 함께 나타나기도 합니다.",
      "겉모습만으로는 심각도를 알 수 없습니다. 쓰러지거나 정신을 잃은 적이 있을 때, 가슴 통증이나 심한 두근거림이 있을 때, 몸을 가누기 힘들 만큼 기운이 없거나 의식이 흐릴 때, 물조차 거의 마시지 못할 때는 기다리지 말고 바로 응급실로 가세요."],
     "", []),
    ("거식증 치료는 어떻게 하나요?",
     ["거식증 치료에서 중요한 것은 체중이나 식사량만 바꾸는 것이 아니라, 몸의 안전을 지키면서 식사에 대한 두려움과 마음의 어려움을 함께 다루는 것입니다. 먼저 현재의 영양 상태와 체중 변화, 맥박·혈압 같은 몸 상태를 확인하고, 필요하면 혈액검사나 심전도 검사를 받아 보는 것이 좋습니다.",
      "영양이 많이 부족한 상태에서는 식사를 갑자기 늘리는 과정에도 몸에 부담이 생길 수 있어, 회복 속도를 조절하며 단계적으로 진행해야 합니다."],
     "", []),
    ("한의원에서는 거식증을 어떻게 진료하나요?",
     ["한의학에서는 먹는 것에 대한 두려움과 불안 같은 마음의 긴장, 그리고 오래 이어진 식사 제한으로 약해진 소화 기능과 기혈의 상태를 함께 살핍니다. 지금의 식사량과 체중 변화, 소화 불편과 더부룩함, 손발이 찬 증상, 잠, 생리 주기까지 자세히 여쭙습니다.",
      "진찰 결과를 바탕으로 한약, 침 등 상태에 맞는 방법을 정합니다. 각 방법을 선택하는 이유와 예상되는 반응을 설명드리고 동의하신 방법부터 시작하며, 복용 중인 약이나 다른 곳에서 받고 있는 치료가 있다면 알려 주세요. 치료 기간과 반응은 사람마다 다릅니다."],
     "", []),
    ("가족은 어떻게 도와주면 좋을까요?",
     ["\"왜 이렇게 안 먹어?\", \"그냥 먹으면 되잖아\" 같은 말은 걱정에서 나왔더라도 당사자에게는 이해받지 못한다는 느낌을 줄 수 있습니다. 대신 \"요즘 밥 먹는 시간이 힘들어 보여\", \"네 몸이 걱정돼. 같이 병원에 가 보자\"처럼 마음을 먼저 알아주는 말이 대화를 여는 데 도움이 됩니다.",
      "강하게 다그치면 갈등과 불안이 커질 수 있지만, 공감과 별개로 필요한 진료와 영양 회복을 미뤄서는 안 됩니다. 특히 청소년은 치료진의 안내에 따라 가족이 식사 회복을 적극적으로 돕는 것이 중요할 수 있습니다."],
     "", []),
    ("회복할 수 있나요? 생활에서 주의할 점이 있나요?",
     ["적절한 치료를 받으면 회복하는 경우가 많습니다. 다만 회복 속도는 사람마다 다르고 좋아졌다가 다시 어려워지는 시기도 있어, 그럴 때 실패로 여기기보다 치료진과 함께 계획을 조정하는 것이 중요합니다.",
      "식사 시간은 일정하게 유지하되, 필요한 식사량과 계획은 영양 상태에 따라 달라지므로 치료진과 함께 정하세요. 체중을 자주 재거나 다른 사람과 체형을 비교하는 행동은 불안을 키울 수 있습니다. 영양 상태가 불안정할 때의 운동은 위험할 수 있어 운동 여부는 의료진의 판단에 따르세요. 식사 전후에 불안이나 죄책감이 들면 혼자 견디기보다 가족이나 치료진에게 이야기해 주세요."],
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
    return ('<details class="qa" id="q%d"%s><summary><span class="q">Q</span>%s</summary><div class="a"><span class="aa">A</span><div>%s</div></div></details>'
            % (i + 1, " open" if i == 0 else "", esc(q), body))


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "거식증(신경성 식욕부진증) — 배가 고파도 먹는 것이 두려운 이유 | 부천 지인한의원"
    desc = "배가 고픈데도 살이 찔까 봐 먹지 못하는 거식증. 초기 증상, 원인, 몸에 주는 영향, 치료와 가족의 역할, 한의원 진료를 부천 지인한의원이 설명합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com/diet/anorexia/")
    head = head.replace("</style>", "  /* ANX:START */" + bf.CSS + EXTRA_CSS + "  /* ANX:END */\n</style>", 1)
    faq = [(d[0], " ".join(d[1])) for d in QA] + list(GENERAL)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    pledge = "".join("<div><b>%s</b>%s</div>" % (esc(b), esc(t)) for b, t in PLEDGE)
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    gen = "\n  ".join(bf.general_block(i, q, a) for i, (q, a) in enumerate(GENERAL))
    art = """<article>
  <div class="eyebrow">다이어트 · 거식증</div>
  <h1>배가 고픈데도<br><em style="font-style:normal;color:var(--seal)">먹는 것이 두렵다면</em></h1>
  <p class="lead">먹는 양이 계속 줄고, 먹고 나면 불안하고, 주변에서 말랐다고 해도 아직 살이 쪘다고 느껴지시나요? 잠깐 지나가는 다이어트와 달리 먹는 것 자체가 두려움이 되었다면 거식증(신경성 식욕부진증)을 살펴볼 때입니다. 초기 신호와 원인, 치료, 가족이 도울 수 있는 방법을 정리했습니다.</p>
  <h2 class="h2b" style="margin-top:26px">진료의 기본 원칙</h2>
  <div class="pledge">%s</div>
  <h2 class="h2b" style="margin-top:30px">거식증 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:34px">자주 묻는 질문</h2>
  %s
  <div class="closing"><b>거식증은 혼자 이겨내야 하는 문제가 아닙니다.</b><p>걱정되는 변화가 보인다면 혼자 견디지 마시고 편하게 상담해 주세요.</p></div>
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 치료는 의료진과 상담하세요.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <h2>다이어트의 다른 안내</h2>
  <div class="sib"><a href="/diet/">다이어트한약</a><a href="/diet/partial-care/">부분다이어트케어</a><a href="/diet/abdominal-obesity/">복부비만(내장지방)</a><a href="/diet/edema/">부종</a><a href="/diet/yo-yo-effect/">요요현상</a><a href="/diet/appetite-control-disorder/">폭식증(식욕조절장애)</a><a href="/diet/anorexia/" aria-current="page">거식증</a><a href="/diet/menopausal-obesity/">갱년기비만</a><a href="/diet/pediatric-obesity/">소아비만</a></div>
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
