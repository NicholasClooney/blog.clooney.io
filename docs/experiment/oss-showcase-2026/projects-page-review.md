# 博客现有 Projects 页评估

看的是 2026-12-23 的 blog.clooney.io/projects/（桌面 1280 宽和窄屏各看了一遍），以及公开仓库里的 `_data/projects.yaml`。

## 结论：需要改版

你说它“更像陈列而不是展示”，我看下来同意，原因有五个，按影响大小排。

1. 首屏没有项目。标题下面先是“Filter by technology”，一共 63 个技术标签，其中 41 个只对应 1 个项目。桌面上第一个项目要滚过一整屏才出现，窄屏上不止一屏。
2. 所有项目一样重。21 张等大的卡片排成三栏，tmux-agents（57 个版本）和一个 Ansible playbook 占一样大的位置。顺序也没按重要性排：第一个是 Subspace Builder，第二个是博客自己。
3. 卡片只回答“是什么”，没回答“为什么值得看”。没有日期、版本、star、状态，也没有一句结果或亮点。缩略图很小（320 宽），看不清界面。
4. 没有接到博客内容。卡片上只有 Link、GitHub，部分有 Timeline。今年 41 篇文章里至少 20 篇能直接挂到某个项目上，现在一篇都没接。
5. 内容过时或缺失。tmux-agents 的文字和配图还是 v1；EDControlRoom 写的是早期方向；Subspace Builder 的截图是 v1.12.0。今年的 5 个公开项目不在页面上：project-fm1、project-ecoflow、ProjectDawn、little-snitch-review-kit、cloudflare-email-to-webhook-worker。

## 小问题

- 标签把技术和主题混在一起（Accessibility、Diagnostics、Orchestration 和 Python、Docker 并列），还有 YAML、JSON、Git 这类区分度很低的标签。
- Private Ingress Engine 的标签写 Nginx，README 写的是 Caddy。
- Project Lighthouse 和 Ansible Role For Umami 的链接指向 NicholasClooney/ 下的旧地址，公开仓库现在在 TheClooneyCollection/ 下。
- 链接里 blog.clooney.io 和 blog.nicholas.clooney.io 两个域名混用。
- 描述长短差别很大，同一行的卡片高度被最长的那张撑开，留出大块空白。

## 值得保留的

- 数据驱动：一个 YAML 文件管全部项目，加字段就能改版，不用重写内容。
- Active 和 Archive 的分法。
- 技术筛选这个功能本身有用，只是不该放在首屏最显眼的位置。
- 没截图的项目用自动生成的 README 卡片代替，观感统一。

## 改版最少要做的事

1. `projects.yaml` 每个项目加字段：`featured`、`year`、`status`、`highlight`（一句亮点）、`posts`（1 到 3 篇文章）、`latest_release`。
2. 页面顺序改成：旗舰项目大卡 → 其余项目 → 筛选（折叠）→ Archive。
3. 更新 tmux-agents、EDControlRoom、Subspace Builder 的文字和图，补上缺的 5 个项目。
4. 标签收敛到 15 个左右。
