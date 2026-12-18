#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
validate_docs.py — فاحص سلامة المشروع الشامل
يفحص: بيانات الحزم (حقول/تفرّد/صفحات)، الروابط المحلية في HTML، روابط Markdown الداخلية،
وتطابق sitemap.xml مع الملفات الفعلية.
الاستخدام:
  python3 scripts/validate_docs.py                  فحص كامل (رمز خروج 0 = سليم)
  python3 scripts/validate_docs.py --write-sitemap  إعادة توليد sitemap.xml ثم الفحص
"""
import json
import os
import re
import sys
# لا نستخدم xml.etree عمداً: بعض بيئات Python (مثل Termux) بلا expat — التحقق بـ regex محمول.

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://alqudimi.github.io/omp-top-200-addons"
REQUIRED_FIELDS = [
    "id", "name", "slug", "type", "typeLabel", "badgeClass", "cat", "catLabel",
    "tags", "downloads", "dl", "desc_ar", "desc_en", "publisher", "date",
    "npm", "repo", "install", "installPi", "rank",
]
errors = []


def err(msg):
    errors.append(msg)


def check_packages():
    path = os.path.join(ROOT, "_dev", "packages.json")
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"_dev/packages.json غير صالح JSON: {e}")
        return []
    if not isinstance(data, list) or not data:
        err("_dev/packages.json يجب أن تكون قائمة غير فارغة")
        return []
    slugs, ranks = {}, {}
    for i, p in enumerate(data):
        label = p.get("slug") or p.get("name") or f"#{i}"
        for f in REQUIRED_FIELDS:
            # repo قد يكون فارغاً شرعياً لبعض الحزم بلا مستودع معروف — يكفي وجود المفتاح
            if f == "repo":
                if f not in p:
                    err(f"حزمة {label}: الحقل المفقود 'repo'")
                continue
            if f not in p or p[f] in (None, ""):
                err(f"حزمة {label}: الحقل المفقود/الفارغ '{f}'")
        s = p.get("slug")
        if s:
            if s in slugs:
                err(f"slug مكرر: {s}")
            slugs[s] = True
            if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", s):
                err(f"slug غير صالح الشكل: {s}")
            page = os.path.join(ROOT, "addon", s + ".html")
            if not os.path.isfile(page):
                err(f"صفحة مفقودة للحزمة {s}: addon/{s}.html")
        r = p.get("rank")
        if r is not None:
            if r in ranks:
                err(f"rank مكرر: {r}")
            ranks[r] = True
        if p.get("install") and p.get("name") and p["install"] != f"omp plugin install {p['name']}":
            err(f"{label}: صيغة install غير موحدة: {p['install']!r}")
        if p.get("installPi") and p.get("name") and p["installPi"] != f"pi install npm:{p['name']}":
            err(f"{label}: صيغة installPi غير موحدة: {p['installPi']!r}")
    expected_ranks = set(range(1, len(data) + 1))
    if set(ranks) != expected_ranks:
        err(f"ranks غير متسلسلة 1..{len(data)} (الناقص: {sorted(expected_ranks - set(ranks))[:10]})")
    addon_dir = os.path.join(ROOT, "addon")
    pages = {fn[:-5] for fn in os.listdir(addon_dir) if fn.endswith(".html")} if os.path.isdir(addon_dir) else set()
    for orphan in sorted(pages - set(slugs)):
        err(f"صفحة في addon/ بلا بيانات: {orphan}.html")
    # data.js موجود ويتضمن window.PACKAGES
    dj = os.path.join(ROOT, "assets", "js", "data.js")
    if not os.path.isfile(dj) or "window.PACKAGES" not in open(dj, encoding="utf-8").read():
        err("assets/js/data.js مفقود أو لا يحتوي window.PACKAGES (أعد التوليد: python3 _dev/build.py)")
    return data


def resolved_exists(base_dir, url):
    url = url.split("#")[0].split("?")[0]
    if not url:
        return True
    target = os.path.normpath(os.path.join(base_dir, url))
    return os.path.exists(target)


def check_html_refs():
    files = [os.path.join(ROOT, "index.html"), os.path.join(ROOT, "404.html")]
    addon_dir = os.path.join(ROOT, "addon")
    if os.path.isdir(addon_dir):
        files += [os.path.join(addon_dir, f) for f in sorted(os.listdir(addon_dir)) if f.endswith(".html")]
    pat = re.compile(r'(?:href|src)="([^"]+)"')
    for fp in files:
        text = open(fp, encoding="utf-8").read()
        for u in pat.findall(text):
            if u.startswith(("http://", "https://", "data:", "mailto:", "#")):
                continue
            if not resolved_exists(os.path.dirname(fp), u):
                err(f"{os.path.relpath(fp, ROOT)}: مرجع محلي مكسور '{u}'")


MD_LINK = re.compile(r"\]\(([^)\s]+)\)")


def check_markdown():
    md_files = []
    for name in ["README.md", "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "CHANGELOG.md"]:
        p = os.path.join(ROOT, name)
        if os.path.isfile(p):
            md_files.append(p)
    docs_dir = os.path.join(ROOT, "docs")
    if os.path.isdir(docs_dir):
        md_files += [os.path.join(docs_dir, f) for f in sorted(os.listdir(docs_dir)) if f.endswith(".md")]
    for fp in md_files:
        text = open(fp, encoding="utf-8").read()
        for u in MD_LINK.findall(text):
            if u.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if not resolved_exists(os.path.dirname(fp), u):
                err(f"{os.path.relpath(fp, ROOT)}: رابط Markdown مكسور '{u}'")


def expected_sitemap_urls(data):
    urls = [SITE + "/"]
    for slug in sorted(p["slug"] for p in data if p.get("slug")):
        urls.append(f"{SITE}/addon/{slug}.html")
    return urls


def write_sitemap(data, lastmod="2026-12-18"):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for u in expected_sitemap_urls(data):
        lines.append("  <url>")
        lines.append(f"    <loc>{u}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    lines.append("")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"sitemap.xml: كُتب {len(expected_sitemap_urls(data))} رابطاً")


def check_sitemap(data):
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.isfile(path):
        err("sitemap.xml مفقود — ولّده بـ: python3 scripts/validate_docs.py --write-sitemap")
        return
    text = open(path, encoding="utf-8").read()
    if "<urlset" not in text or "<loc>" not in text:
        err("sitemap.xml غير صالح: يفتقد <urlset>/<loc>")
        return
    locs = [m.strip() for m in re.findall(r"<loc>([^<]+)</loc>", text)]
    expected = expected_sitemap_urls(data)
    if locs != expected:
        err(f"sitemap.xml لا يطابق المحتوى (في الخريطة {len(locs)}، المتوقع {len(expected)}) — أعد توليده")
    for extra in ("llms.txt", "robots.txt"):
        if not os.path.isfile(os.path.join(ROOT, extra)):
            err(f"{extra} مفقود في جذر المشروع")


def main(argv):
    write = "--write-sitemap" in argv
    data = check_packages()
    if write and data:
        write_sitemap(data)
    check_html_refs()
    check_markdown()
    if data:
        check_sitemap(data)
    if errors:
        print(f"فشل الفحص: {len(errors)} خطأ:")
        for e in errors[:80]:
            print(" -", e)
        return 1
    print(f"OK: {len(data) if data else 0} حزمة، كل الروابط الداخلية والبيانات وخريطة الموقع سليمة.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
