# -*- coding: utf-8 -*-
"""원장 칼럼 공용 생성기. 칼럼 정의(dict)를 받아 /columns/<slug>/index.html 생성.
사용: scripts/columns_src/<slug>.py 에서 build_column.build(CFG) 호출 → build_columns.py → apply_nav.py 순서로 실행.
가이드: docs/column-guideline.md"""
import json, os, re
import build_fees as bf
esc = bf.esc
SITE = "https://jeeinclinic.com"
EXTRA_CSS = (".memo a,.refs a{color:var(--pine);text-decoration:underline;text-underline-offset:2px}\n.lead.concl{font-weight:500}\n"
             ".fig{margin:0 0 18px}.fig img{width:100%;height:auto;border-radius:14px;display:block}.fig figcaption{font-size:12.5px;color:var(--ink-soft);margin-top:6px;text-align:center}\n"
             ".refs{font-size:13px;color:var(--ink-soft);line-height:1.75;padding-left:20px;margin:0 0 20px}.refs li{margin:0 0 6px}\n"
             ".sum5{padding-left:20px;margin:0 0 10px}.sum5 li{margin:0 0 6px}\n.steps{padding-left:20px;margin:6px 0}\n")


def gtable(cap, heads, rows):
    h = "".join('<th scope="col">%s</th>' % esc(x) for x in heads)
    b = "".join("<tr>" + "".join(("<th scope=\"row\">%s</th>" if j == 0 else "<td>%s</td>") % esc(x) for j, x in enumerate(r)) + "</tr>" for r in rows)
    return '<div class="ft-wrap"><table class="ft"><caption>%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (esc(cap), h, b)


def a_text(paras, bullets, steps):
    return " ".join(list(paras) + list(bullets) + list(steps))


def qa_html(i, d):
    body = "".join("<p>%s</p>" % esc(p) for p in d["paras"])
    if d.get("bullets"):
        body += "<ul>" + "".join("<li>%s</li>" % esc(b) for b in d["bullets"]) + "</ul>"
    if d.get("steps"):
        body += '<ol class="steps">' + "".join("<li>%s</li>" % esc(b) for b in d["steps"]) + "</ol>"
    for t in d.get("tables", []):
        body += gtable(*t)
    if d.get("after"):
        body += "".join("<p>%s</p>" % esc(p) for p in d["after"])
    if d.get("fig"):
        f = d["fig"]
        body += '<figure class="fig"><img src="%s" alt="%s" width="%s" height="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (f[0], esc(f[1]), f[2], f[3], esc(f[4]))
    if d.get("srcs"):
        body += '<p class="memo">참고 자료 · ' + " / ".join('<a href="%s" target="_blank" rel="noopener nofollow">%s</a>' % (esc(u), esc(n)) for n, u in d["srcs"]) + "</p>"
    return ('<details class="qa" id="q%d"%s><summary><span class="q">Q</span>%s</summary><div class="a"><span class="aa">A</span><div>%s</div></div></details>'
            % (i + 1, " open" if i == 0 else "", esc(d["q"]), body))


def build(c):
    slug = c["slug"]
    url = "%s/columns/%s/" % (SITE, slug)
    out = os.path.join(bf.ROOT, "columns", slug, "index.html")
    src = open(bf.TEMPLATE, encoding="utf-8").read()
    he = src.index("</head>")
    head = src[:he]
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(c["title_tag"]), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(c["desc"]), head, count=1)
    head = head.replace("https://jeeinclinic.com/clinic/parking/", url)
    head = head.replace("</style>", "  /* COL:START */" + bf.CSS + EXTRA_CSS + "  /* COL:END */\n</style>", 1)
    qas = c["qa"]
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": d["q"], "acceptedAnswer": {"@type": "Answer", "text": a_text(d["paras"], d.get("bullets", []), d.get("steps", [])) + (" " + " ".join(d["after"]) if d.get("after") else "")}} for d in qas]}
    mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + "#webpage", "url": url,
           "name": c["h1_plain"], "inLanguage": "ko", "datePublished": c["date"], "dateModified": c.get("reviewed", c["date"]), "lastReviewed": c.get("reviewed", c["date"]),
           "author": {"@id": SITE + "/about/#doctor"}, "reviewedBy": {"@id": SITE + "/about/#doctor"},
           "publisher": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"},
           "about": c["about"],
           "citation": [{"@type": "ScholarlyArticle", "name": r["name"], "author": r["author"], "isPartOf": r["journal"],
                         "datePublished": r["year"], "sameAs": ("https://doi.org/" + r["doi"]) if r.get("doi") else r["url"]} for r in c["refs"]]}
    qa = "\n  ".join(qa_html(i, d) for i, d in enumerate(qas))
    fig = c.get("fig")
    figh = ('<figure class="fig"><img src="%s" alt="%s" width="%s" height="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (fig[0], esc(fig[1]), fig[2] if len(fig) > 2 else 900, fig[3] if len(fig) > 3 else 600, esc(fig[4]) if len(fig) > 4 else "※ 이해를 돕기 위한 일러스트입니다.")) if fig else ""
    pqh = ('<div class="sec lead-q"><p style="margin:0 0 10px;font-size:14px;color:var(--ink-soft)">환자분 질문</p><p style="margin:0;font-weight:700">%s</p></div>\n  ' % esc(c["patient_q"])) if c.get("patient_q") else ""
    refs = "".join('<li>%s <a href="%s" target="_blank" rel="noopener nofollow">원문</a></li>' % (esc(r["vancouver"]), ("https://doi.org/" + r["doi"]) if r.get("doi") else r["url"]) for r in c["refs"])
    summ = "".join("<li>%s</li>" % esc(s) for s in c["summary5"])
    art = """<article>
  <div class="eyebrow"><a href="/columns/">원장 칼럼</a> › %s</div>
  <h1>%s</h1>
  <p class="byline">글·감수 <strong><a href="/about/" style="color:inherit">이은혜</a></strong> 한의사 (지인한의원 대표원장) · 작성일 %s · 최종 검토일 %s</p>
  %s%s
  <p class="lead concl">%s</p>
  <h2 class="h2b" style="margin-top:30px">세부 내용 Q&amp;A</h2>
  %s
  <h2 class="h2b" style="margin-top:30px">환자를 위한 요약</h2>
  <ol class="sum5">%s</ol>
  <p class="src">%s</p>
  <h2 class="h2b" style="margin-top:30px">참고문헌</h2>
  <p class="src" style="margin-top:0">%s</p>
  <ol class="refs">%s</ol>
  <p class="src">※ 이 글은 일반적인 의학 정보이며 개인의 진단·치료를 대신하지 않습니다. 정확한 진단과 처방은 진찰 후 의료진과 상담하세요.</p>
  <div class="ctas">
    <a class="c-call" href="tel:0507-1387-2933">📞 0507-1387-2933</a>
    <a class="c-kakao" href="https://pf.kakao.com/_xmxhmpxj/chat" target="_blank" rel="noopener">💬 카카오톡 문의</a>
    <a class="c-naver" href="https://booking.naver.com/booking/13/bizes/185044" target="_blank" rel="noopener">네이버 예약</a>
  </div>
  <p class="sub" style="margin-top:14px"><a href="/columns/" style="font-weight:700">다른 원장 칼럼 보기 →</a></p>
</article>""" % (esc(c["crumb"]), c["h1_html"], c["date"], c.get("reviewed", c["date"]), pqh, figh, esc(c["lead"]), qa, summ, esc(c["indiv"]),
                 esc(c["refs_note"]), refs)
    rest = src[he + len("</head>"):]
    a0, a1 = rest.index("<article>"), rest.index("</article>") + len("</article>")
    page = head + "</head>" + rest[:a0] + art + rest[a1:]
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in (mwp, faq))
    page = page.replace("</head>", ld + "</head>", 1)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page)
    # columns.json / sitemap 갱신
    cj = os.path.join(bf.ROOT, "data", "columns.json")
    data = json.load(open(cj, encoding="utf-8"))
    u = "/columns/%s/" % slug
    data = [x for x in data if x["url"] != u]
    data.append({"url": u, "title": c["list_title"], "date": c["date"], "topic": c["topic"], "summary": c["list_summary"]})
    json.dump(data, open(cj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sm = os.path.join(bf.ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if url not in s:
        s = s.replace("</urlset>", "<url><loc>%s</loc></url>\n</urlset>" % url)
        open(sm, "w", encoding="utf-8").write(s)
    print("written", out)
