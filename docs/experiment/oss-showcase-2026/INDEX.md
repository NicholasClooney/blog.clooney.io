# 2026 开源项目资料包：索引

整理日期：2026-12-23。来源只有公开页面：GitHub 公开仓库列表、各仓库 README 和 CHANGELOG、blog.clooney.io 的 Projects 页、时间线和文章列表。没有登录任何账号，没有改动任何仓库或博客。

## 文件

- `INDEX.md`：本文件。
- `projects.json`：全部项目的结构化记录（给 agent 用）。
- `projects/<slug>.md`：每个项目一份记录（给人看）。
- `blog-content-map.md`：2026 年全部 41 篇文章，按项目和主题归类，标出引流关系和内容缺口。
- `projects-page-review.md`：博客现有 Projects 页的评估。
- `proposals.md`：三套展示方案、位置建议、成本和推荐。
- `HANDOVER.md`：给 project life 主 agent 的交接说明。
- `mockups/`：四张样稿的源文件和样稿用图（样稿本身在 Claude 设计画布里）。

## 项目一览（18 个）

| 项目 | 层级 | 建仓 | star | 相关文章 | 截图 | 现 Projects 页 |
| --- | --- | --- | --- | --- | --- | --- |
| [tmux-agents](projects/tmux-agents.md) | 旗舰 | 2026-10 | 2 | 6 | 有 | 在 |
| [Project Stone Age](projects/project-stone-age.md) | 旗舰 | 2026-09 | 11 | 0 | 有 | 在 |
| [EDControlRoom](projects/edcontrolroom.md) | 旗舰 | 2026-05 | 2 | 1 | 有 | 在 |
| [skills](projects/skills.md) | 旗舰 | 2026-11 | 0 | 2 | 无 | 在 |
| [11ty Subspace Builder](projects/subspace-builder.md) | 旗舰 | 2025-05 | 5 | 5 | 有 | 在 |
| [project-fm1](projects/project-fm1.md) | 旗舰（新） | 2026-12 | 0 | 0 | 无 | 不在 |
| [EcoFlow BLE Board (project-ecoflow)](projects/project-ecoflow.md) | 扎实 | 2026-12 | 0 | 2 | 有 | 不在 |
| [ghostty-theme-picker](projects/ghostty-theme-picker.md) | 扎实 | 2026-05 | 0 | 1 | 有 | 在 |
| [itslam-web](projects/itslam-web.md) | 扎实 | 2026-07 | 0 | 0 | 有 | 在 |
| [Project Etho](projects/project-etho.md) | 扎实 | 2026-02 | 2 | 0 | 有 | 在 |
| [ProjectSpire](projects/projectspire.md) | 扎实 | 2026-04 | 0 | 1 | 有 | 在 |
| [ProjectDawn](projects/projectdawn.md) | 扎实 | 2026-03 | 0 | 1 | 有 | 不在 |
| [Private Ingress Engine Template](projects/private-ingress-engine.md) | 扎实 | 2026-02 | 0 | 1 | 有 | 在；标签写的是 Nginx |
| [little-snitch-review-kit](projects/little-snitch-review-kit.md) | 小工具 | 2026-05 | 0 | 0 | 无 | 不在 |
| [cloudflare-email-to-webhook-worker](projects/cloudflare-email-to-webhook-worker.md) | 小工具 | 2026-04 | 0 | 1 | 无 | 不在 |
| [SwiftyBites](projects/swiftybites.md) | 小工具 | 2026-04 | 0 | 3 | 无 | 不在 |
| [dotfiles](projects/dotfiles.md) | 长期维护 | 2015-01 | 18 | 3 | 有 | 在 |
| [Personal Digital Garden (blog.clooney.io)](projects/blog.md) | 长期维护 | 2025-05 | 0 | 1 | 有 | 在 |

层级说明：旗舰 = 建议放首屏重点讲；扎实 = 有完整故事或在线地址；小工具 = 建议放“小实验”一栏；长期维护 = 不是今年新建但今年一直在更新。

## 年度数字（截至 2026-12-23）

- 今年新建的公开仓库（不含 fork）：15 个。
- 今年的博客文章：41 篇。
- tmux-agents：不到三个月 57 个版本。
- skills：19 个。
- Subspace Builder：11 套主题，v2.0.0。
- 今年新项目里 star 最多：Project Stone Age（11）。

## 今年有更新的老项目

- TheClooneyCollection/project-resume：2025-10 建仓，2026-03 仍有提交；在线 resume.nicholas.clooney.io；配套文章 2026-02-06 Running Eleventy + Puppeteer in Docker on macOS (Colima)。
- TheClooneyCollection/ansible-macOS-playbook：2022 建仓，2026-05 仍有提交。
- TheClooneyCollection/ansible-project-lighthouse：2025-09 建仓，2026-11 仍有提交；博客 Projects 页上的链接写的是 NicholasClooney/ 下的旧地址。
- NicholasClooney/Shapez2-Blueprints：2025-01 建仓，2026-01 最后提交。

## 没放进来的

- 别人的项目的 fork：NicholasClooney/fork-VeRantyx (上游 Ag3497120/VeRantyx)；NicholasClooney/fork-tidepool-fm1 (上游 pjh-133/tidepool-fm1)；NicholasClooney/fork-OpenXR-OSX；NicholasClooney/fork-tailscale-sentinel。
- 2025 年及更早、今年没动的：TheClooneyCollection/apk-transfer-kit (2025, 5 stars)；TheClooneyCollection/project-joy (2025)；TheClooneyCollection/project-luna (2025)；TheClooneyCollection/project-top-secret (2025)；TheClooneyCollection/ansible-role-umami (2025)；TheClooneyCollection/codex-prompts (2025)；TheClooneyCollection/swift-tiny-objects (2025)；NicholasClooney/3D-Models (2025)；NicholasClooney/project-vault (2025)。

## 需要 Nicholas 确认的问题

1. Cosmic Civilization Builder（cosmos.clooney.io）在博客 Projects 页上，但没有公开仓库。它算开源项目吗？要不要放进展示页？
2. 四个 fork（fork-VeRantyx、fork-tidepool-fm1、fork-OpenXR-OSX、fork-tailscale-sentinel）是别人的项目。要不要单独做一栏“我参与或改过的项目”，还是不放？
3. 2026-04-16 的文章 rtc-bridge 打了 open-source 标签，但我没找到公开的 rtc-bridge 仓库。
4. Project Stone Age 的许可证是 PolyForm Noncommercial（非商用）。页面标题用“open source”还是“built in the open / 公开项目”？
5. project-ecoflow、ProjectDawn、ghostty-theme-picker、ProjectSpire 等仓库没检测到 LICENSE，要不要先补上再展示？
6. tmux-agents v2.10.0 提到的 website 地址是什么？
7. SwiftyBites 和 Swift 系列文章的对应关系是我推断的，对吗？

## 取图时要知道的一件事

多数仓库的截图放在 Git LFS 里，raw.githubusercontent.com 只会返回指针文件而不是图片。展示页要用这些图，需要从 LFS 取原图再放进博客的图片管线，不能直接外链 raw 地址。已确认能直接取到的只有 tmux-agents 的主图和 project-ecoflow 的两张图。

## 今天没读到的

- 各仓库的 GitHub release 页（抓取服务对 github.com 限流，不是网站拒绝）。所以 Project Stone Age 和 EDControlRoom 的具体版本号待补。
