# HirePilot — 窄而精的 AI 求职工具垂直站

一个只做「AI 求职/简历工具」评测的高 RPM 细分站。与主站 `tanhaosheng.github.io`(泛门户)形成互补:
主站铺面,本站立权威。

- 站点地址(上线后):`https://tanhaosheng.github.io/hirepilot/`
- 主题:简历生成器 / 求职信 / 面试准备 / ATS 优化 / LinkedIn / 求职 AI
- 变现:以 **affiliate 佣金为主**(单注册 $10–30 或 20–30% 复购),AdSense 为辅

---

## 一、在 GitHub 上建站(3 步)

> GitHub 规则:每个账号**只有 1 个** `<用户名>.github.io` 用户站。第二个站必须做成
> **项目站**(子路径),或换账号 / 买自定义域名。下面用「项目站」方案,零成本最快上线。

### 1. 新建仓库
- 打开 https://github.com/new
- Repository name 填:`hirepilot`(站点会出现在 `tanhaosheng.github.io/hirepilot`)
- 选 **Public**(GitHub Pages 免费需要公开仓库)
- 不要勾 README(我们本地已有),直接 Create repository

### 2. 推送本目录内容
```bash
cd /Users/xx/Desktop/hirepilot
git init
git add .
git commit -m "HirePilot v1: 4 seed articles + SEO scaffold"
git branch -M main
git remote add origin https://github.com/tanhaosheng/hirepilot.git
git push -u origin main
```

### 3. 开启 GitHub Pages
- 仓库 → Settings → Pages
- Source 选 **Deploy from a branch** → branch: `main` → folder: `/ (root)`
- Save,等 1–2 分钟
- 访问 `https://tanhaosheng.github.io/hirepilot/` 验证

> 想升级为独立域名(对权威/RPM 更好):买 `hirepilot.com` → 仓库加 `CNAME` 文件写域名
> → DNS 解析到 GitHub(Pages 设置里填自定义域并开启 HTTPS)。

---

## 二、变现(不要漏)

1. **AdSense**:登录 AdSense → 站点 → 添加站点 → 填 `tanhaosheng.github.io/hirepilot`
   (复用同一 `ca-pub-3090420115329103`)。自动广告代码已全局注入,审核通过即生效。
2. **Affiliate(主力)**:文章里的工具链接已带 `rel="nofollow noopener"`。去各工具
   affiliate 计划(Teal / Kickresume / Rezi / Jobscan 等)拿专属链接,替换 `href` 即可。
   这一块 RPM 通常远高于广告。

## 三、收录

- Search Console → 添加属性 → URL 前缀 `https://tanhaosheng.github.io/hirepilot/`
- 验证后 → Sitemaps → 提交 `sitemap.xml`(已生成)
- 新文章发布后重跑 `python3 scripts/build_sitemap.py .` 再提交一次

## 四、日常加文章

1. 复制任一 `best-*.html` 改内容,文件放根目录
2. 在 `data/articles.json` 加一条(`category` 决定「相关文章」分组)
3. 运行:
   ```bash
   python3 scripts/seo_inject.py .
   python3 scripts/build_sitemap.py .
   git add . && git commit -m "add article" && git push
   ```

## 五、内容路线图(做到 20–30 篇再冲 AdSense)

- Resume:免费 vs 付费对比 / Teal vs Kickresume 深度横评 / 护士/工程师/教师专用简历
- Cover Letter:ChatGPT 提示词模板 / 转行求职信 / 无经验求职信
- Interview:技术岗 / 行为面试 / 案例面试 / 薪资谈判话术(AI 辅助)
- ATS:常见被拒原因 / 关键词怎么埋 / 模板避坑
- LinkedIn:AI 优化简介 / 冷 outreach 模板 / 帖子生成
- Job Search:AI 自动投递工具测评 / 招聘信息聚合 / 面试日程管理

## 六、与主站的关系(防链接农场)

两站同属你、内容互补,**少量自然互链没问题**(如主站 AI 板块提一句"求职工具看 HirePilot")。
但**不要**做大量站群互相堆链接、或用一堆外壳站全指向主站——那是 Google SpamBrain
重点打击的链接农场。保持每站内容独立有用即可。
