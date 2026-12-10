# -*- coding: utf-8 -*-
"""원장 칼럼 /columns/herbal-liver/ 생성. python3 scripts/build_herbal_liver.py && python3 scripts/build_columns.py && python3 scripts/apply_nav.py (scripts/에서)
의료법 제56조 제2항 준수: '안전' 단정·보장 표현 없음, 연구 결과는 출처와 함께 최소한의 수치만."""
import json, os, re
import build_fees as bf
esc = bf.esc
OUT = os.path.join(bf.ROOT, "columns", "herbal-liver", "index.html")
TITLE_Q = "기운이 없어서 한약이 먹고 싶은데, 먹고 있는 양약과 영양제가 많아서 간에 무리가 없을지 고민입니다. 한약 먹어도 될까요?"
LEAD = ("한약은 대부분 간에 무리를 주지 않아서, 너무 걱정하지 않으셔도 됩니다. "
        "양약과 영양제를 많이 드시는 분은 복용 기록을 먼저 확인하고, 한약 전후로 간수치 혈액검사를 비교해 드리니 걱정을 줄이고 복용하실 수 있습니다.")

S_META = ("Lee NH 외, Risk levels of herb-induced liver injury in Korea: from a meta-analysis, Integr Med Res 2020", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7903345")
S_COH = ("한약 사용과 약인성 간손상 전국 코호트 연구, Front Pharmacol 2025", "https://www.frontiersin.org/articles/10.3389/fphar.2025.1498124/full")
S_COMB = ("배수현 외, 한·양방 약물 병용에 따른 간 기능 안전성 평가, 대한한방내과학회지 2013", "https://koreascience.kr/article/JAKO201321241028535.pdf")
S_PNU = ("서형범 외, 한약복용이 한방병원 입원환자의 간 기능에 미치는 영향, 대한한방내과학회지 2019", "https://koreascience.or.kr/article/JAKO201911563174415.pdf")

QA = [
    ("한약이 간에 부담을 준다는 말을 많이 들었는데, 사실인가요?",
     ["한약 복용 후 간손상이 생겼다는 보고가 있는 것은 사실이지만, 드문 일입니다. 한국에서 이뤄진 연구 9편, 대상자 8,625명을 합쳐 분석한 2020년 메타분석에서 한약으로 인한 간손상 발생률은 0.49%였습니다. 입원 환자만 따로 보면 0.62%였고, 저자들은 이를 입원 환자에서 보고된 합성의약품 간손상 발생률(0.7~1.4%)보다 낮은 수준이라고 비교했습니다.",
      "국내 67만여 명을 분석한 2025년 전국 단위 코호트 연구에서도 한방 의료기관 방문과 한약 처방 시기의 간손상 위험은 크지 않은 것(상대위험도 각각 1.01, 0.99)으로 나타났습니다.",
      "한약도 간에 영향을 줄 수 있다는 점은 인정하되, 그 빈도가 낮다는 뜻입니다."],
     [S_META, S_COH]),
    ("양약과 영양제를 많이 먹고 있는데, 같이 먹어도 되나요?",
     ["한약과 양약을 함께 복용한 경우를 본 연구가 있습니다. 한방병원 입원환자 69명이 한약과 양약을 함께 복용하며 약 4주 간격으로 간·신장 기능 검사를 받았는데, 약으로 인한 간손상은 한 건도 없었습니다. 일부 수치가 오른 경우도 있었지만 모두 정상 상한치의 2배 미만이었습니다.",
      "다만 복용하는 약이 많을수록 어떤 약이 어떻게 겹치는지를 먼저 확인해야 합니다. 그래서 지인한의원에서는 처방 전에 드시는 약의 목록을 꼭 확인합니다."],
     [S_COMB]),
    ("진료 때 무엇을 가져가면 되나요?",
     ["아래 자료를 준비해 주시면 정확하게 확인할 수 있습니다.",
      "① 병원·약국 처방전이나 약 봉투 (약 이름과 용량이 보이는 것)  ② 영양제, 건강기능식품 (병이나 상자 사진도 괜찮습니다)  ③ 최근 건강검진이나 혈액검사 결과 (간수치 AST, ALT가 있는 것)",
      "처방전이 있으면 복용 중인 약의 이름과 용량, 기간을 정확히 알 수 있어서, 한약을 구성할 때 조심할 부분을 미리 살필 수 있습니다."],
     []),
    ("간수치는 어떻게 확인하나요?",
     ["간수치는 지인한의원에서 한약 복용 전과 후로 나누어 검사할 수 있습니다. 이미 최근 검사 결과를 알고 계시다면 그 수치를 알려 주시면 됩니다.",
      "한약 복용 전후의 간수치를 비교하는 방법은 한방병원에서도 쓰고 있으며, 부산대 한방병원에서도 입원환자 54명의 한약 복용 전후 간기능 검사를 비교한 연구가 있습니다."],
     [S_PNU]),
    ("이미 간수치가 높으면 한약을 못 먹나요?",
     ["간수치가 높다고 해서 일률적으로 못 드시는 것은 아닙니다. 다만 이런 경우에는 원인을 먼저 확인하고, 수치와 복용 중인 약을 함께 보면서 처방을 신중히 정합니다. 검사 결과가 있으면 꼭 알려 주세요."],
     []),
]

EXTRA_CSS = ".memo a{color:var(--pine);text-decoration:underline;text-underline-offset:2px}\n.lead.concl{font-weight:500}\n.fig{margin:0 0 18px}.fig img{width:100%;height:auto;border-radius:14px;display:block}.fig figcaption{font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center}\n"


def block(i, d):
    q, paras, srcs = d
    body = "".join("<p>%s</p>" % esc(p) for p in paras)
    if srcs:
        body += '<p class="memo">참고 자료 · ' + " / ".join('<a href="%s" target="_blank" rel="noopener nofollow">%s</a>' % (esc(u), esc(n)) for n, u in srcs) + "</p>"
    return ('<details class="qa" id="q%d"%s><summary><span class="q">Q</span>%s</summary><div class="a"><span class="aa">A</span><div>%s</div></div></details>'
            % (i + 1, " open" if i == 0 else "", esc(q), body))


def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "한약 먹어도 될까요? 양약·영양제를 많이 먹는데 간은 괜찮을까요 | 부천 지인한의원 원장 칼럼"
    desc = "양약과 영양제를 많이 드시는 분이 한약 복용 전에 궁금해하는 간 걱정. 한약과 간손상에 관한 연구와, 지인한의원의 복용 기록 확인·간수치 검사 방법을 안내합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com/columns/herbal-liver/")
    head = head.replace("</style>", "  /* HL:START */" + bf.CSS + EXTRA_CSS + "  /* HL:END */\n</style>", 1)
    faq = [(TITLE_Q, LEAD)] + [(d[0], " ".join(d[1])) for d in QA]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    qa = "\n  ".join(block(i, d) for i, d in enumerate(QA))
    art = """<article>
  <div class="eyebrow"><a href="/columns/">원장 칼럼</a> › 한약 상담</div>
  <h1>한약 먹어도 될까요?<br><em style="font-style:normal;color:var(--seal)">양약·영양제가 많아 간이 걱정됩니다</em></h1>
  <p class="byline">글·감수 <strong><a href="/about/" style="color:inherit">이은혜</a></strong> 한의사 (지인한의원 대표원장)</p>
  <div class="sec lead-q"><p style="margin:0 0 10px;font-size:14px;color:var(--ink-soft)">환자분 질문</p><p style="margin:0;font-weight:700">%s</p></div>
  <figure class="fig"><img src="/images/column-herbal-energy.webp" alt="한약을 마시며 밝게 웃는 여러 세대 가족을 그린 일러스트" width="900" height="600" loading="lazy"><figcaption>※ 이해를 돕기 위한 일러스트입니다.</figcaption></figure>
  <p class="lead concl">%s</p>
  <h2 class="h2b" style="margin-top:30px">세부 내용 Q&amp;A</h2>
  %s
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 처방은 진찰 후 의료진과 상담하세요.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <p class="sub" style="margin-top:14px"><a href="/columns/" style="font-weight:700">다른 원장 칼럼 보기 →</a></p>
</article>""" % (esc(TITLE_Q), esc(LEAD), qa)
    rest = src[he + len("</head>"):]
    a0, a1 = rest.index("<article>"), rest.index("</article>") + len("</article>")
    page = head + "</head>" + rest[:a0] + art + rest[a1:]
    page = page.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(ld, ensure_ascii=False), 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    print("written", OUT)

if __name__ == "__main__":
    build()
