# -*- coding: utf-8 -*-
"""작성 현황표(본인 전용). 사이트에 올리지 않고 파일로만 전달한다.

  python3 scripts/status_report.py /tmp/out/site-status-v1.html

- 메뉴 계획표(menu_config.py)의 각 항목이 공개 중인지(내용 페이지 있음) 아직인지 보여 준다.
- 메뉴에 없는 공개 페이지(칼럼·생활한방노트 등)도 따로 모아 보여 준다.
"""
import datetime, html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from menu_config import MENU  # noqa: E402
import site_state as ss  # noqa: E402


def norm(x):
    return (x[0], x[1], list(x[2]) if len(x) > 2 else [])


def status(label, url, subs):
    k = ss.kind(url)
    if k in ("ext", "content"):
        return "done"
    return "auto" if any(status(*norm(s)) in ("done", "auto") for s in subs) else "todo"


seen_done, seen_all = set(), set()


def count(label, url, subs):
    st = status(label, url, subs)
    internal = ss.is_page_url(url)
    if internal and (st == "done" or not subs):
        seen_all.add(url)
        if st == "done":
            seen_done.add(url)
    for s in subs:
        count(*norm(s))


def render(label, url, subs):
    st = status(label, url, subs)
    mark = {"done": "✅", "auto": "📂", "todo": "⬜"}[st]
    note = {"done": "공개 중", "auto": "하위 항목 공개 → 목록 자동", "todo": "미작성(숨김)"}[st]
    u = "" if not ss.is_page_url(url) else '<span class="u">%s</span>' % html.escape(url)
    kids = "".join(render(*norm(s)) for s in subs)
    li = '<li class="%s"><span class="m">%s</span> <span class="l">%s</span> <span class="n">%s</span> %s' % (
        st, mark, html.escape(label), note, u)
    if kids:
        li += "<ul>%s</ul>" % kids
    return li + "</li>"


def group_counts(kids):
    d, a = set(), set()

    def walk(label, url, subs):
        st = status(label, url, subs)
        if ss.is_page_url(url) and (st == "done" or not subs):
            a.add(url)
            if st == "done":
                d.add(url)
        for s in subs:
            walk(*norm(s))

    for k in kids:
        walk(*norm(k))
    return len(d), len(a)


def other_pages():
    menu_urls = set()

    def walk(items):
        for x in items:
            l, u, s = norm(x)
            menu_urls.add(u)
            walk(s)

    for _, kids in MENU:
        walk(kids)
    out = []
    for d, _, fs in os.walk(ROOT):
        if ".git" in d.split(os.sep):
            continue
        for f in fs:
            if not f.endswith(".html") or d == ROOT:
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
            url = "/" + (rel[:-len("index.html")] if rel.endswith("/index.html") else rel)
            if url in menu_urls or rel.startswith(("scripts/", "internal/")) and ss.read_marks(p) != "content":
                continue
            if ss.read_marks(p) != "content":
                continue
            m = re.search(r"<title>(.*?)</title>", open(p, encoding="utf-8").read(), re.S)
            out.append((url, html.unescape(m.group(1)).strip() if m else url))
    return sorted(out)


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/out/site-status.html"
    for _, kids in MENU:
        for k in kids:
            count(*norm(k))
    blocks, rows = [], []
    for group, kids in MENU:
        d, a = group_counts(kids)
        pct = int(100 * d / a) if a else 0
        rows.append('<tr><td>%s</td><td>%d</td><td>%d</td><td><div class="bar"><i style="width:%d%%"></i></div></td></tr>'
                    % (html.escape(group), d, a - d, pct))
        blocks.append('<details%s><summary><b>%s</b> <span class="cnt">%d / %d 공개</span></summary><ul class="tree">%s</ul></details>'
                      % (" open" if d else "", html.escape(group), d, a, "".join(render(*norm(k)) for k in kids)))
    others = other_pages()
    olist = "".join('<li><span class="l">%s</span> <span class="u">%s</span></li>' % (html.escape(t), html.escape(u)) for u, t in others)
    today = datetime.date.today().strftime("%Y-%m-%d")
    doc = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>지인한의원 홈페이지 작성 현황 (본인 전용)</title>
<style>
:root{--paper:#F3F0E4;--ink:#22271F;--soft:#5D6455;--pine:#2B4232;--deep:#17231A;--ochre:#B8792C;--line:rgba(34,39,31,.14)}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.7 'Noto Sans KR',-apple-system,'Malgun Gothic',sans-serif}
.w{max-width:860px;margin:0 auto;padding:22px 18px 60px}h1{font-size:22px;color:var(--deep);margin:0 0 4px}.sub{color:var(--soft);font-size:13px;margin-bottom:18px}
.tot{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 18px}.tot div{background:#FFFDF4;border:1px solid var(--line);border-radius:12px;padding:10px 16px}.tot b{display:block;font-size:22px;color:var(--pine)}
table{width:100%%;border-collapse:collapse;background:#FFFDF4;border:1px solid var(--line);border-radius:12px;overflow:hidden;margin-bottom:20px}
td,th{padding:8px 12px;border-bottom:1px solid var(--line);text-align:left;font-size:14px}th{background:#EAE6D4}
.bar{height:8px;background:#E4DFC9;border-radius:6px;min-width:90px}.bar i{display:block;height:8px;background:var(--pine);border-radius:6px}
.f{display:flex;gap:8px;margin:0 0 12px}.f button{font:inherit;font-size:13px;font-weight:700;border:1.5px solid var(--pine);background:#FFFDF4;color:var(--pine);border-radius:999px;padding:6px 14px;cursor:pointer}.f button.on{background:var(--pine);color:#F3F0E4}
details{background:#FFFDF4;border:1px solid var(--line);border-radius:12px;margin-bottom:10px;padding:4px 14px}summary{cursor:pointer;padding:8px 0;font-size:15.5px}.cnt{color:var(--ochre);font-size:12.5px;font-weight:700;margin-left:6px}
ul{list-style:none;padding-left:18px;margin:2px 0}ul.tree{padding-left:0}li{margin:2px 0}.u{color:var(--soft);font-size:12px;margin-left:4px;word-break:break-all}.n{font-size:11.5px;color:var(--soft)}
li.todo>.l{color:var(--soft)}li.done>.l{font-weight:700;color:var(--pine)}li.auto>.l{font-weight:700}
body.only-done li.todo{display:none}body.only-todo li.done:not(:has(li.todo)),body.only-todo li.auto:not(:has(li.todo)){display:none}
.sec{margin-top:26px}h2{font-size:16px;color:var(--deep)}
</style></head><body><div class="w">
<h1>지인한의원 홈페이지 작성 현황</h1><div class="sub">%(today)s 기준 · 본인 전용 파일입니다(사이트에는 올라가지 않습니다)</div>
<div class="tot"><div><b>%(done)d</b>메뉴 항목 공개 중</div><div><b>%(todo)d</b>미작성(방문자에게 숨김)</div><div><b>%(oth)d</b>메뉴 밖 공개 페이지</div></div>
<table><tr><th>메뉴</th><th>공개</th><th>미작성</th><th>진행</th></tr>%(rows)s</table>
<div class="f"><button class="on" data-m="">전체</button><button data-m="only-done">공개 중만</button><button data-m="only-todo">미작성만</button></div>
%(blocks)s
<div class="sec"><h2>메뉴 밖에서 공개 중인 페이지 (%(oth)d)</h2><details><summary>목록 펼치기</summary><ul>%(olist)s</ul></details></div>
<p class="sub" style="margin-top:22px">✅ 내용이 있어 공개 중 · 📂 하위 항목이 공개되어 목록 페이지가 자동으로 생김 · ⬜ 아직 안 만들었고 방문자에게는 보이지 않음</p>
</div><script>document.querySelectorAll('.f button').forEach(function(b){b.onclick=function(){document.querySelectorAll('.f button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');document.body.className=b.dataset.m}})</script>
</body></html>""" % dict(today=today, done=len(seen_done), todo=len(seen_all) - len(seen_done), oth=len(others),
                         rows="".join(rows), blocks="".join(blocks), olist=olist)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, "w", encoding="utf-8").write(doc)
    print("현황표:", out_path, "| 공개 %d / 계획 %d / 메뉴 밖 %d" % (len(seen_done), len(seen_all), len(others)))


if __name__ == "__main__":
    main()
