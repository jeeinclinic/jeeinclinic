# -*- coding: utf-8 -*-
"""모든 공개 페이지의 meta description·canonical·OG/Twitter 태그를 빠짐없이 보강한다(없는 것만 추가, 있는 값은 건드리지 않음).
apply_nav.py 끝에서 자동 호출되며, 각 build_*.py 이후 다시 실행해도 같은 결과가 나온다(멱등).
리다이렉트 안내 페이지(noindex·meta refresh)는 건너뛴다."""
import html, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://jeeinclinic.com"
OG_IMG = SITE + "/images/og-main.png"
SITE_NAME = "부천한의원 지인한의원 2010년부터 중동한의원"

# description 이 없는 허브(메뉴 안내) 페이지용 — 페이지 경로 → 설명
DESC = {
    "pain/pelvis-hip/index.html": "꼬리뼈통증, 산후골반통, 이상근증후군, 천장관절증후군 등 골반·고관절 주변 통증 안내 페이지를 모아 두었습니다. 부천 지인한의원이 항목별로 설명합니다.",
    "eent/eye/index.html": "안구건조와 유루증 등 눈이 불편할 때 확인할 안내 페이지를 모아 두었습니다. 부천 지인한의원이 원인과 진료 방법을 항목별로 설명합니다.",
}


def files():
    out = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    extra = [os.path.relpath(os.path.join(d, f), ROOT) for d, _, fs in os.walk(ROOT)
             if ".git" not in d and not d.startswith(os.path.join(ROOT, "scripts")) for f in fs if f.endswith(".html")]
    return sorted(r for r in (set(out) | set(extra)) if os.path.exists(os.path.join(ROOT, r)) and not r.startswith(("scripts/", "internal/")))


def url_of(rel):
    d = os.path.dirname(rel)
    return SITE + "/" + (d + "/" if d else "")


def main():
    changed = 0
    for rel in files():
        path = os.path.join(ROOT, rel)
        src = open(path, encoding="utf-8").read()
        if "noindex" in src or 'http-equiv="refresh"' in src or "<head" not in src:
            continue
        s = src
        title_m = re.search(r"<title>(.*?)</title>", s, flags=re.S)
        if not title_m:
            continue
        title = title_m.group(1).strip()
        # 생성기가 주차장 안내 템플릿에서 복사해 온 OG 제목·설명은 페이지 자신의 값으로 교체
        if rel != "clinic/parking/index.html" and 'property="og:title" content="주차장 안내' in s:
            s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: '<meta property="og:title" content="%s">' % title, s, count=1)
            dm0 = re.search(r'<meta name="description" content="(.*?)"', s, flags=re.S)
            if dm0:
                s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: '<meta property="og:description" content="%s">' % dm0.group(1), s, count=1)
        add = []
        # description
        dm = re.search(r'<meta name="description" content="(.*?)"', s, flags=re.S)
        if not dm:
            desc = DESC.get(rel)
            if desc:
                add.append('<meta name="description" content="%s">' % html.escape(desc, quote=True))
        else:
            desc = dm.group(1)
        # canonical
        if 'rel="canonical"' not in s:
            add.append('<link rel="canonical" href="%s">' % url_of(rel))
        cur_url = (re.search(r'<link rel="canonical" href="(.*?)"', s) or [None, url_of(rel)])[1]
        # OG / Twitter
        og = []
        if 'property="og:type"' not in s: og.append('<meta property="og:type" content="website">')
        if 'property="og:site_name"' not in s: og.append('<meta property="og:site_name" content="%s">' % SITE_NAME)
        if 'property="og:title"' not in s: og.append('<meta property="og:title" content="%s">' % title)
        if desc and 'property="og:description"' not in s: og.append('<meta property="og:description" content="%s">' % desc)
        if 'property="og:url"' not in s: og.append('<meta property="og:url" content="%s">' % cur_url)
        if 'property="og:image"' not in s:
            og += ['<meta property="og:image" content="%s">' % OG_IMG,
                   '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">']
        if 'property="og:locale"' not in s: og.append('<meta property="og:locale" content="ko_KR">')
        if 'name="twitter:card"' not in s: og.append('<meta name="twitter:card" content="summary_large_image">')
        if 'name="twitter:image"' not in s: og.append('<meta name="twitter:image" content="%s">' % OG_IMG)
        add += og
        if not add:
            if s != src:
                open(path, "w", encoding="utf-8").write(s)
                changed += 1
            continue
        block = "\n".join(add) + "\n"
        # description·canonical 은 <title> 바로 뒤에, OG 는 canonical 뒤(없으면 title 뒤)에 넣되 한 번에 삽입
        s = s.replace(title_m.group(0), title_m.group(0) + "\n" + block.rstrip("\n"), 1)
        if s != src:
            open(path, "w", encoding="utf-8").write(s)
            changed += 1
    print("meta applied: %d files changed" % changed)


if __name__ == "__main__":
    main()
