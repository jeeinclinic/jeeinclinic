# -*- coding: utf-8 -*-
"""공개 상태에 맞춰 '목록 페이지'를 정리한다. (apply_nav.py 가 매번 먼저 실행한다)

- 내용이 없는 페이지는 만들지 않는다. 예전에 만든 '준비 중' 페이지는 발견하는 대로 지운다.
- 하위 항목이 하나라도 공개된 상위 항목은 자동 목록 페이지(MENU-HUB)를 만들어, 공개된 하위 항목만 보여 준다.
- 하위 항목이 모두 사라지면 목록 페이지도 지운다. 내용 페이지는 절대 건드리지 않는다.
- 목록 페이지는 검색 제외(noindex), sitemap 제외.
"""
import hashlib, html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from menu_config import MENU  # noqa: E402
import site_state as ss  # noqa: E402

MARK = ss.MARK_HUB

TPL = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
%(mark)s
<title>%(label)s | 부천 지인한의원</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://jeeinclinic.com%(url)s">
<link rel="icon" type="image/png" href="/images/favicon-512.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@500;700;900&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  :root{--paper:#F3F0E4;--paper-deep:#EAE6D4;--ink:#22271F;--ink-soft:#5D6455;--pine:#2B4232;--pine-deep:#17231A;--ochre:#B8792C;--ochre-soft:#F0E1C6;--seal:#B23A2E;--line:rgba(34,39,31,.13)}
  *{box-sizing:border-box}
  body{margin:0;background:var(--paper);color:var(--ink);font-family:'Noto Sans KR',-apple-system,'Malgun Gothic',sans-serif;line-height:1.85}
  h1,h2,h3{font-family:'Noto Serif KR',serif;word-break:keep-all}
  a{color:inherit}
  .wrap{max-width:720px;margin:0 auto;padding:0 22px}
  header{position:sticky;top:0;z-index:50;background:rgba(243,240,228,.97);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
  .topbar{max-width:720px;margin:0 auto;padding:14px 22px;display:flex;align-items:center;justify-content:space-between}
  .brand{display:flex;align-items:center;gap:10px;text-decoration:none}
  .brand .bseal{width:34px;height:34px;border-radius:7px;background:#B23A2E;color:#FBF6E8;display:flex;align-items:center;justify-content:center;font-family:'Noto Serif KR',serif;font-weight:900;font-size:13px}
  .brand .btxt{display:flex;flex-direction:column;line-height:1.25}
  .brand .b1{font-family:'Noto Serif KR',serif;font-weight:900;font-size:16.5px;color:var(--pine-deep)}
  .brand .b2{font-weight:500;font-size:9.5px;color:var(--ink-soft);letter-spacing:1.8px}
  .home-btn,.top-call{white-space:nowrap;font-size:13px;font-weight:700;text-decoration:none;padding:8px 14px;border-radius:9px}
  .home-btn{color:var(--pine);border:1.5px solid var(--pine)}
  .top-call{background:var(--pine);color:#F3F0E4}
  @media (max-width:420px){.brand .b2{display:none}.home-btn,.top-call{padding:7px 10px;font-size:12.5px}}
  article{padding:56px 0 60px}
  .eyebrow{font-size:12px;font-weight:700;letter-spacing:3px;color:var(--ochre);margin-bottom:14px}
  h1{font-size:clamp(26px,5vw,36px);font-weight:900;line-height:1.4;color:var(--pine-deep);margin:0 0 22px}
  .soon{background:#FFFDF4;border-left:4px solid var(--ochre);border-radius:0 13px 13px 0;padding:22px 24px;font-size:15.5px;margin-bottom:28px}
  .ctas{display:flex;gap:9px;flex-wrap:wrap;margin-bottom:34px}
  .ctas a{flex:1;min-width:130px;text-align:center;padding:13px 10px;border-radius:11px;font-size:13.5px;font-weight:700;text-decoration:none}
  .c-call{background:var(--pine);color:#F3F0E4}.c-kakao{background:#FEE500;color:#3C1E1E}.c-naver{background:#03C75A;color:#fff}
  h2{font-size:17px;font-weight:900;color:var(--pine-deep);margin:0 0 10px}
  .sib{display:flex;flex-wrap:wrap;gap:8px}
  .sib a{font-size:14px;font-weight:700;text-decoration:none;color:var(--pine);border:1.5px solid var(--line);background:#FFFDF4;padding:8px 14px;border-radius:999px}
  .sib a[aria-current]{background:var(--pine);color:#F3F0E4;border-color:var(--pine)}
</style>
</head>
<body>
<header>
  <div class="topbar">
    <a class="brand" href="/"><span class="bseal">知人</span><span class="btxt"><span class="b1">지인한의원</span><span class="b2">부천 중동 · JEEIN CLINIC</span></span></a>
    <span style="display:flex;gap:8px;align-items:center"><a class="home-btn" href="/">🏠 홈</a><a class="top-call" href="tel:0507-1387-2933">0507-1387-2933</a></span>
  </div>
</header>
<div class="wrap">
<article>
  <div class="eyebrow">%(group)s</div>
  <h1>%(label)s</h1>
  <div class="soon"><strong>안내 페이지를 준비하고 있습니다.</strong><br>자세한 내용은 곧 정리해 드리겠습니다. 그 전에 궁금하신 점은 전화나 카카오톡으로 편하게 문의해 주세요.</div>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
%(sib)s
</article>
</div>
</body>
</html>
"""


def hub_page(label, url, trail, chips):
    sib = '  <h2>%s 안내</h2>\n  <div class="sib">%s</div>' % (
        html.escape(label), "".join('<a href="%s">%s</a>' % (u, html.escape(l)) for l, u in chips))
    out = TPL % dict(mark=MARK, label=html.escape(label), url=url, group=html.escape(trail), sib=sib)
    return re.sub(r'<div class="soon">.*?</div>',
                  '<div class="soon"><strong>아래에서 해당하는 항목을 선택해 주세요.</strong><br>'
                  '궁금하신 점은 전화나 카카오톡으로 편하게 문의해 주세요.</div>', out, count=1, flags=re.S)


def sync(verbose=True):
    """예전 준비 중 페이지·불필요한 목록 페이지 삭제, 필요한 목록 페이지 생성/갱신."""
    need = ss.hubs(MENU)
    removed = made = 0
    for d, _, fs in os.walk(ROOT):
        if ".git" in d.split(os.sep) or "index.html" not in fs:
            continue
        p = os.path.join(d, "index.html")
        k = ss.read_marks(p)
        if k == "content":
            continue
        url = "/" + os.path.relpath(d, ROOT).replace(os.sep, "/") + "/"
        if k == "old" or (k == "hub" and url not in need):
            os.remove(p)
            removed += 1
            try:
                os.removedirs(d)  # 비면 폴더도 정리
            except OSError:
                pass
    for url, (label, trail, chips) in sorted(need.items()):
        p = ss.fpath(url)
        if os.path.exists(p) and ss.read_marks(p) == "content":
            continue
        out = hub_page(label, url, trail, chips)
        sig = "<!-- hub-sig:%s -->" % hashlib.md5(out.encode("utf-8")).hexdigest()[:12]
        out = out.replace(MARK, MARK + "\n" + sig, 1)  # 내용이 같으면 다시 쓰지 않는다(메뉴 삽입과 무관하게 비교)
        if not os.path.exists(p) or sig not in open(p, encoding="utf-8").read():
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w", encoding="utf-8").write(out)
            made += 1
    if verbose:
        print("menu sync: 준비중 페이지 삭제 %d, 목록 페이지 생성/갱신 %d" % (removed, made))
    return removed, made


def main():
    sync()


if __name__ == "__main__":
    main()
