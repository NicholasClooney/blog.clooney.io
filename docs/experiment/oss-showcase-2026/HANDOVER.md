# 交接说明：给 project life 主 agent

日期：2026-12-23。这份资料由 Claude Duet 里的一个任务整理，Nicholas 要求存一份给你，之后他会在这上面继续迭代展示方式。

## 这是什么

Nicholas 想做一个页面，展示他 2026 年做的全部开源项目，同时觉得博客现有的 Projects 页“更像陈列而不是展示”。这个文件夹里是：项目资料、博客内容地图、现有页面的评估、三套展示方案和样稿。

## 文件夹内容（`oss-showcase-2026/`）

- `INDEX.md`：总索引、年度数字、没放进来的仓库、需要 Nicholas 确认的 7 个问题。先读这个。
- `projects.json`：18 个项目的结构化记录。字段：slug、name、tier（层级）、repo、repo_url、created、pushed、stars、lang、licence、live、one（一句话）、what（做什么）、tech、hooks（亮点）、releases、shots（截图在哪）、posts（可引流的文章）、timeline、on_page（在现有 Projects 页上的状态）、notes。另有 older_active_2026、not_2026、forks_not_included、questions_for_nicholas、year_numbers。
- `projects/<slug>.md`：每个项目一份给人读的记录，内容同上。
- `blog-content-map.md`：2026 年 41 篇文章按项目和主题归类；哪些项目缺文章；三种引流接法。
- `projects-page-review.md`：现有 Projects 页的评估，结论是需要改版，附五个原因和最少要做的事。
- `proposals.md`：A 实在型、B 炫酷型、C 折中型三套首页方案，D 项目详情页，放置建议，推荐，以及“一个项目还是两个”的建议。
- `mockups/`：两轮样稿的源文件、画布排布、样稿用图、生成脚本和当天的主题配色副本。第二轮文件清单在 `mockups/README.md`。样稿本身在 Nicholas 的 Claude 设计画布“2026 开源项目展示页方案”里。

## 使用时要注意

- 所有内容都来自 2026-12-23 读到的公开页面。star 数、版本号、最后提交日期会变，用之前请对着仓库再核一遍。
- 标了“推断”的对应关系（主要在内容地图里）没有经过 Nicholas 确认。
- 样稿里的英文文案是示意稿，不是 Nicholas 的原话。方括号 `[POST TO WRITE: …]` 表示那篇文章还不存在。
- 没有读到 GitHub release 页（抓取被限流），Project Stone Age 和 EDControlRoom 的具体版本号是空的。
- 多数仓库的截图在 Git LFS 里，raw.githubusercontent.com 拿不到原图。
- 只展示公开仓库。私有仓库一个都没有收录，也不要从这份资料推断私有仓库的存在。
- 2026-12-23 晚 Nicholas 已选 B 年度回顾，并说年度回顾和 Projects 页是两个分开的东西，Projects 页里带一个入口。配色也定了：独立配色做成一个博客主题，年度回顾默认用它，读者可以切回自己选的主题。详见 `proposals.md` 的第二轮和第三轮。深色版加了层次、Projects 页有了新样稿，这两样还等他看。

## 还没做的

- 没有改动博客、仓库或任何线上内容。
- 没有写任何新文章。内容缺口列在 `blog-content-map.md` 第二节。
- 2026-12-23 21:48 深色版的颜色定了：石墨（中性深灰，底色 #23262B），浅色版不变。Projects 页的新样稿他认可，Featured 是五个项目（tmux-agents、Project Stone Age、EDControlRoom、11ty Subspace Builder、skills）。主题条目草稿在 `mockups/theme-entry-draft.yaml`，每一轮的经过在 `mockups/README.md`。
- 2026-12-23 21:50 他说石墨深色版的绿用得太多也太亮，要照浅色版的用色方式来：亮绿（#C6F432）只留在最上面的 “2026”，链接和小标签换成安静的绿（#A9C379），四个大数字用正文颜色。深色版的 “2026” 他定了用亮绿的字，不用色块（21:54）。
