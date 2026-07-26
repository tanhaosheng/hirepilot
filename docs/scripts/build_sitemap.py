#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HirePilot sitemap + robots.txt 生成器
读取 data/articles.json, 输出 sitemap.xml 与 robots.txt (含 /hirepilot 子路径)。

用法:
  python3 build_sitemap.py <站点根目录>
"""
import json
import os
import sys
from datetime import date

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://tanhaosheng.github.io/hirepilot"
TODAY = date.today().isoformat()


def main():
    path = os.path.join(ROOT, "data", "articles.json")
    arts = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            arts = json.load(f).get("articles", [])

    urls = [f"{SITE}/"]
    for a in arts:
        f = a.get("file")
        if f:
            urls.append(f"{SITE}/{f}")

    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        xml += "  <url>\n"
        xml += f"    <loc>{u}</loc>\n"
        xml += f"    <lastmod>{TODAY}</lastmod>\n"
        xml += "    <changefreq>weekly</changefreq>\n"
        xml += "    <priority>0.8</priority>\n"
        xml += "  </url>\n"
    xml += "</urlset>\n"

    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)

    robots = "User-agent: *\nAllow: /\n\n"
    robots += f"Sitemap: {SITE}/sitemap.xml\n"
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)

    print(f"HirePilot sitemap 生成完成: {len(urls)} 个 URL")


if __name__ == "__main__":
    main()
