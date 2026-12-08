# -*- coding: utf-8 -*-
"""사이트 안 링크(/로 시작)가 실제 파일을 가리키는지, '준비 중'·빈 페이지를 가리키지 않는지 검사한다."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import site_state as ss  # noqa: E402

bad = []
n = 0
for d, _, fs in os.walk(ROOT):
    if ".git" in d.split(os.sep):
        continue
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding="utf-8").read()
        s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
        for h in re.findall(r'<a [^>]*?href="(/[^"#?]*)', s):
            n += 1
            t = os.path.join(ROOT, h.strip("/"))
            ok = os.path.isfile(t) or (h.endswith("/") and os.path.isfile(os.path.join(t, "index.html")) and ss.published(h)) or h == "/"
            if not ok:
                bad.append((os.path.relpath(p, ROOT), h))
print("검사한 링크 %d개, 깨진/미공개 링크 %d개" % (n, len(bad)))
for r, h in sorted(set(bad))[:60]:
    print("  ", r, "->", h)
sys.exit(1 if bad else 0)
