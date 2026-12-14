# -*- coding: utf-8 -*-
"""사이트 공개 상태 판정(메뉴·링크·현황표가 같이 쓴다).

원칙: 내용이 있는 페이지만 공개한다.
- 내용 페이지(content) : <루트>/<주소>/index.html 이 있고 아래 표시가 하나도 없는 것
- 목록 페이지(hub)     : 자동 생성되는 안내 목록. 공개된 하위 항목이 1개 이상일 때만 만들어진다.
- 그 외(미작성)        : 파일이 없다 → 메뉴·'다른 안내' 링크·사이트 어디에도 나타나지 않는다.

내용을 채우려면 해당 주소에 index.html 을 만들기만 하면 된다(build_xxx.py 가 만든다).
다음에 apply_nav.py 를 돌리면 메뉴·목록·링크에 자동으로 나타난다.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MARK_HUB = "<!-- MENU-HUB -->"                       # 자동 생성 목록 페이지
OLD_MARKS = ("<!-- MENU-PLACEHOLDER -->", "<!-- PAIN-PART -->")  # 예전 '준비 중' 페이지(발견하면 지운다)


def is_page_url(url):
    """사이트 안의 페이지 주소인가(외부 링크·앵커·홈 제외)."""
    return url.startswith("/") and "#" not in url and url != "/" and url.endswith("/")


def fpath(url):
    return os.path.join(ROOT, url.strip("/"), "index.html")


def read_marks(path):
    s = open(path, encoding="utf-8").read()
    if any(m in s for m in OLD_MARKS):
        return "old"
    if MARK_HUB in s:
        return "hub"
    return "content"


def kind(url):
    """ext(외부·앵커·홈) / missing / old / hub / content"""
    if not is_page_url(url):
        return "ext"
    p = fpath(url)
    if not os.path.isfile(p):
        return "missing"
    return read_marks(p)


def has_content(url):
    return kind(url) in ("ext", "content")


def published(url):
    """링크를 걸어도 되는가."""
    return kind(url) in ("ext", "content", "hub")


def _norm(x):
    return (x[0], x[1], list(x[2]) if len(x) > 2 else [])


def prune(items):
    """공개할 항목만 남긴 트리. 각 노드 = dict(label, url, subs, content)."""
    out = []
    for x in items:
        label, url, subs = _norm(x)
        subs2 = [n for n in prune(subs) if not (n["url"] == url and n["label"] == label)]  # 이름·주소가 모두 같은 하위 항목만 뺀다(주소만 같고 이름이 다르면 유지)
        content = kind(url) in ("ext", "content")
        if content or subs2:
            out.append(dict(label=label, url=url, subs=subs2, content=content))
    return out


def pruned_menu(menu):
    """[(그룹, [노드...])] — 공개 항목이 하나도 없는 그룹은 뺀다."""
    res = []
    for group, kids in menu:
        nodes = prune(kids)
        if nodes:
            res.append((group, nodes))
    return res


def to_tuples(nodes):
    """메뉴 렌더러가 쓰는 (이름, 주소[, 하위]) 형태로 변환."""
    return [(n["label"], n["url"], to_tuples(n["subs"])) if n["subs"] else (n["label"], n["url"]) for n in nodes]


def hubs(menu):
    """필요한 목록 페이지: {주소: (이름, 경로표시, [(하위이름, 하위주소)])}"""
    res = {}

    def walk(nodes, trail):
        for n in nodes:
            if not n["content"] and n["subs"] and is_page_url(n["url"]):
                chips = res.setdefault(n["url"], (n["label"], " · ".join(trail), []))[2]
                for s in n["subs"]:
                    if is_page_url(s["url"]) and (s["label"], s["url"]) not in chips:
                        chips.append((s["label"], s["url"]))
            walk(n["subs"], trail + [n["label"]])

    for group, nodes in pruned_menu(menu):
        walk(nodes, [group])
    return res
