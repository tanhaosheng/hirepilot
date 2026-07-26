#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HirePilot SEO 注入脚本 (单主题垂直站版)
给文章页补齐: OG/Twitter、Article JSON-LD、AdSense、GA、面包屑导航、页脚、
点赞容器(#like-box)、相关文章容器(#related-articles) 及前端脚本。
幂等: 已注入则跳过。

用法:
  python3 seo_inject.py <站点根目录>
"""
import json
import os
import re
import sys
from html import escape

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://tanhaosheng.github.io/hirepilot"
SITE_NAME = "HirePilot"
ADS_CLIENT = "ca-pub-3090420115329103"
GA_ID = "G-NE8DYNMNYZ"

MARKER = "<!--hp-seo-->"

CAT_LABEL = {
    "resume": "Resume Builders",
    "cover-letter": "Cover Letters",
    "interview": "Interview Prep",
    "ats": "ATS Optimizers",
    "linkedin": "LinkedIn Tools",
    "jobsearch": "Job Search AI",
}

SKIP = {"index.html", "404.html"}


def load_articles():
    path = os.path.join(ROOT, "data", "articles.json")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return {a.get("file"): a for a in data.get("articles", [])}


def html_attr(s):
    return escape(s, quote=True)


def inject(html, fname, art):
    if MARKER in html:
        return html, "skip"
    m = re.search(r'<link rel="canonical" href="([^"]+)">', html)
    canonical = m.group(1) if m else f"{SITE}/{fname}"
    tm = re.search(r"<title>(.*?)</title>", html, re.S)
    title = tm.group(1).strip() if tm else (art.get("title") or fname)
    dm = re.search(r'name="description" content="([^"]+)"', html)
    desc = dm.group(1).strip() if dm else (art.get("description") or "")
    date = art.get("date") or "2026-07-27"
    cat = art.get("category", "")
    label = CAT_LABEL.get(cat, "Tools")

    og = f'''    {MARKER}
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="{SITE_NAME}">
    <meta property="og:locale" content="en_US">
    <meta property="og:title" content="{html_attr(title)}">
    <meta property="og:description" content="{html_attr(desc)}">
    <meta property="og:url" content="{html_attr(canonical)}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{html_attr(title)}">
    <meta name="twitter:description" content="{html_attr(desc)}">
'''
    if m:
        html = html.replace(m.group(0), m.group(0) + "\n" + og, 1)
    else:
        html = html.replace("<head>", "<head>\n" + og, 1)

    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": desc,
        "url": canonical,
        "datePublished": date,
        "dateModified": date,
        "author": {"@type": "Organization", "name": SITE_NAME},
        "publisher": {"@type": "Organization", "name": SITE_NAME},
        "mainEntityOfPage": {"@type": "WebPage", "@id": canonical}
    }, ensure_ascii=False)
    head_end = f'''    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADS_CLIENT}" crossorigin="anonymous"></script>
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
    <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA_ID}');</script>
    <script type="application/ld+json">{json_ld}</script>
'''
    html = html.replace("</head>", head_end + "</head>", 1)

    nav = f'''    <nav style="font-size:14px;padding:14px 0;color:#5b6776;border-bottom:1px solid #e3e9f2;margin-bottom:24px;max-width:920px;margin-left:auto;margin-right:auto;">
      <a href="index.html" style="color:#2563EB;text-decoration:none;">&#127968; Home</a> &rsaquo;
      <a href="index.html#{cat}" style="color:#2563EB;text-decoration:none;">{label}</a>
    </nav>
'''
    html = re.sub(r"<body[^>]*>", lambda x: x.group(0) + "\n" + nav, html, count=1)

    tail = f'''    <div id="like-box"></div>
    <div id="related-articles"></div>
    <script src="assets/likes.js"></script>
    <script src="assets/related.js"></script>
    <footer style="margin-top:44px;padding:34px 20px;background:#0f1b33;color:#fff;text-align:center;font-size:14px;">
      <p>
        <a href="index.html" style="color:#7dd3fc;text-decoration:none;">Home</a> &middot;
        <a href="best-ai-resume-builders.html" style="color:#7dd3fc;text-decoration:none;">Resume Builders</a> &middot;
        <a href="best-ai-cover-letter-generators.html" style="color:#7dd3fc;text-decoration:none;">Cover Letters</a> &middot;
        <a href="ai-interview-prep-tools.html" style="color:#7dd3fc;text-decoration:none;">Interview Prep</a> &middot;
        <a href="best-ats-resume-scanners.html" style="color:#7dd3fc;text-decoration:none;">ATS</a> &middot;
        <a href="about.html" style="color:#7dd3fc;text-decoration:none;">About</a> &middot;
        <a href="privacy.html" style="color:#7dd3fc;text-decoration:none;">Privacy</a>
      </p>
      <p style="opacity:.7;margin-top:10px;">&copy; 2026 {SITE_NAME} &middot; AI tools that actually get you hired</p>
    </footer>
'''
    html = html.replace("</body>", tail + "    </body>", 1)
    return html, "ok"


def main():
    arts = load_articles()
    files = sorted(f for f in os.listdir(ROOT)
                   if f.endswith(".html") and f not in SKIP)
    ok = 0
    for f in files:
        fpath = os.path.join(ROOT, f)
        with open(fpath, encoding="utf-8") as fh:
            html = fh.read()
        new_html, status = inject(html, f, arts.get(f, {}))
        if new_html != html:
            with open(fpath, "w", encoding="utf-8") as fh:
                fh.write(new_html)
        if status == "ok":
            ok += 1
    print(f"HirePilot SEO 注入完成: 新注入 {ok} 篇, 跳过 {len(files)-ok} 篇")


if __name__ == "__main__":
    main()
