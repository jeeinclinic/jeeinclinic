# -*- coding: utf-8 -*-
"""개인정보처리방침(/privacy/) 생성. python3 scripts/build_privacy.py && python3 scripts/apply_nav.py (scripts/에서)
※ 초안: 개인정보보호위원회 '개인정보 처리방침 작성지침' 항목 중 홈페이지에 해당하는 사항. 원장 확인 필요(책임자·보유기간·원내 처리방침과의 정합)."""
import os, re
import build_fees as bf
esc = bf.esc
OUT = os.path.join(bf.ROOT, "privacy", "index.html")
DATE = "2026년 12월 10일"

SECS = [
 ("1. 처리하는 개인정보와 목적", [
  "지인한의원(이하 '한의원')의 홈페이지(jeeinclinic.com)는 회원가입이나 온라인 문의 입력란을 두지 않으며, 이름·연락처 같은 개인정보를 홈페이지에서 직접 입력받지 않습니다.",
  "다만 방문 통계와 화면 이용 분석을 위해 아래 '자동으로 수집되는 정보'가 처리됩니다. 전화, 카카오톡 채널, 네이버 예약, 다이어트환 주문서(구글 설문) 등 외부 서비스를 이용하시는 경우에는 해당 서비스가 정한 개인정보 처리방침이 적용되며, 한의원은 상담·예약·주문에 필요한 범위에서만 정보를 이용합니다.",
  "진료 과정에서 처리하는 환자의 개인정보는 한의원 내에서 별도로 안내하고 동의받은 내용에 따릅니다."]),
 ("2. 자동으로 수집되는 정보와 이용 목적", [
  "한의원은 홈페이지 이용 현황을 파악하고 내용을 개선하기 위해 아래 분석 도구를 사용합니다.",
  "· Google Analytics (Google LLC) — 방문 페이지, 방문 일시, 유입 경로, 기기·브라우저 종류, 대략적인 지역, IP 주소, 쿠키 식별값 등 이용 통계 분석",
  "· Microsoft Clarity (Microsoft Corp.) — 클릭·스크롤 위치와 화면 이용 흐름(히트맵·화면 기록), 기기·브라우저 종류, IP 주소, 쿠키 식별값 등 화면 이용 분석",
  "이 정보로 특정 개인을 알아보거나 개인 맞춤형 광고를 하지 않으며, 방문자의 이름·연락처·건강 정보는 수집하지 않습니다."]),
 ("3. 쿠키의 사용과 거부 방법", [
  "위 분석 도구는 쿠키와 유사한 기술을 사용합니다. 쿠키 저장은 웹브라우저 설정(설정 > 개인정보 및 보안 > 쿠키)에서 거부하거나 삭제할 수 있습니다. 쿠키를 거부해도 홈페이지 이용에는 지장이 없습니다.",
  "Google Analytics는 구글이 제공하는 'Google Analytics 차단 브라우저 부가기능'으로, Microsoft Clarity는 브라우저의 쿠키·추적 차단 기능으로 수집을 막을 수 있습니다."]),
 ("4. 개인정보의 국외 이전", [
  "분석 도구를 이용하는 과정에서 위 자동 수집 정보가 아래 사업자의 해외 서버로 전송·보관될 수 있습니다.",
  "· 이전받는 자: Google LLC (미국), Microsoft Corp. (미국)",
  "· 이전되는 항목·목적: 위 2항의 정보 / 방문 통계 및 화면 이용 분석",
  "· 이전 시기·방법: 홈페이지 방문 시 네트워크를 통해 자동 전송",
  "· 보유·이용 기간: 분석 목적 달성 시까지 각 사업자가 정한 보관 기간에 따릅니다."]),
 ("5. 정보주체의 권리", [
  "이용자는 한의원에 대해 자신의 개인정보 열람·정정·삭제·처리정지를 요구할 수 있으며, 아래 연락처로 문의하시면 지체 없이 조치하겠습니다. 쿠키 거부 방법은 위 3항을 참고해 주세요."]),
 ("6. 개인정보의 안전성 확보", [
  "한의원은 개인정보가 분실·도난·유출되지 않도록 접근 권한을 최소한으로 제한하고, 필요한 기술적·관리적 보호 조치를 하고 있습니다."]),
 ("7. 개인정보 보호책임자와 문의", [
  "· 개인정보 보호책임자: 이은혜 (대표원장)",
  "· 전화: 0507-1387-2933 · 이메일: jeeinhanbang@naver.com",
  "· 주소: 경기 부천시 원미구 소향로 135 3층",
  "개인정보 침해에 관한 상담이나 신고는 개인정보침해신고센터(국번 없이 118), 개인정보 분쟁조정위원회(1833-6972)에 문의하실 수 있습니다."]),
 ("8. 처리방침의 변경", [
  "이 방침은 %s부터 적용됩니다. 내용이 바뀌면 이 페이지에 변경 사항을 공개합니다." % DATE]),
]

def build():
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    title = "개인정보처리방침 | 부천 지인한의원"
    desc = "지인한의원 홈페이지의 개인정보 처리방침입니다. 방문 분석 도구(구글 애널리틱스, 마이크로소프트 클래리티) 사용과 쿠키 거부 방법을 안내합니다."
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", "https://jeeinclinic.com/privacy/")
    head = head.replace("</style>", "  /* PV:START */.pv h2{font-size:16px;margin:26px 0 8px}.pv p{font-size:14.5px;line-height:1.85;margin:0 0 6px;word-break:keep-all}\n  /* PV:END */\n</style>", 1)
    body = ""
    for h, ps in SECS:
        body += "<h2>%s</h2>" % esc(h) + "".join("<p>%s</p>" % esc(p) for p in ps) + "\n  "
    art = """<article class="pv">
  <div class="eyebrow">개인정보처리방침</div>
  <h1>개인정보처리방침</h1>
  <p class="lead">지인한의원은 이용자의 개인정보를 소중히 다루며, 홈페이지에서 처리되는 정보와 그 목적을 아래와 같이 안내합니다.</p>
  %s
</article>""" % body
    rest = src[he + len("</head>"):]
    a0, a1 = rest.index("<article>"), rest.index("</article>") + len("</article>")
    page = head + "</head>" + rest[:a0] + art + rest[a1:]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    print("written", OUT)

if __name__ == "__main__":
    build()
