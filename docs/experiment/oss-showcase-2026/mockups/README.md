# 样稿源文件

四张样稿在 Claude 的设计画布“2026 开源项目展示页方案”里可以直接看和改。这里是同一份源文件的备份，方便以后重做。

- `Main.dc.html`：A 实在型，案例索引
- `YearInReview.dc.html`：B 炫酷型，2026 年度回顾
- `Bento.dc.html`：C 折中型，Bento 拼图
- `ProjectDetail.dc.html`：D 项目详情页（以 tmux-agents 为例）
- `canvas.json`：画布上的排布

样稿里的图片在画布里是上传件，源文件中写成 `/_blob/<id>`，对应关系：

| 文件 | 来源（公开仓库里的路径） | 尺寸 |
| --- | --- | --- |
| assets/tmux-main.jpg | tmux-agents: docs/shots/main-driving-four-missions.png | 1400×947（原图缩小） |
| assets/sa-marina.jpg | project-stone-age: docs/screenshots/marina-village.png | 583×366（网页截取，分辨率低） |
| assets/sa-vision.jpg | project-stone-age: docs/screenshots/vision-pro.png | 600×337（网页截取，分辨率低） |
| assets/ed-routes.jpg | EDControlRoom: docs/assets/screenshots/intro-routes.png | 1166×730（网页截取） |
| assets/sub-retro.jpg | 11ty-subspace-builder: assets/images/theme-previews/retro-futurist-light.webp | 1200×750（网页截取放大） |
| assets/eco-web.jpg | project-ecoflow: docs/images/web-board.png | 1400×1305（原图缩小） |
| assets/eco-term.jpg | project-ecoflow: docs/images/terminal-board.png | 1190×578（原图） |

这些图只为样稿准备。正式页面请从仓库取原图（多数在 Git LFS 里）。样稿里的英文文案是我根据 README 和博客写的示意稿，方括号里的 `[POST TO WRITE: …]` 是还没有的文章。

## 第二轮（2026-12-23 晚，Nicholas 选了 B 之后）

画布现在有两页。第一页“三套初稿”是 A、C 和 A 风格的详情页；第二页“B 年度回顾：深浅和主题”是新做的：

- `YearInReview.dc.html`：年度回顾，独立配色深色（截图已去白底）
- `YearInReview-lime-light.dc.html`：年度回顾，独立配色浅色
- `YearInReview-glass-light.dc.html`、`YearInReview-glass-dark.dc.html`：用博客默认主题 Soft Glass 的颜色、字体、圆角渲染的整页
- `ThemeSheet.dc.html`：年度回顾首屏在博客全部主题下的样子（10 个主题条目、18 种浅深组合）
- `ProjectDetail-lime-dark / lime-light / glass-light / glass-dark.dc.html`：项目详情页，改成和年度回顾同一套版式语言，四种配色各一版
- `Projects-Entry.dc.html`：Projects 页顶部的年度回顾入口卡片，Soft Glass 浅深各一

这些文件都由 `generate_year_in_review.py` 从一份模板加一组配色变量生成。配色变量来自博客公开仓库的 `_data/themes.yaml`（当天的副本是 `themes-snapshot-2026-12-23.yaml`）。只用了每套主题的 bg、ink、muted、accent、rule、surface、字体和圆角，没有复刻各主题自己的装饰样式（`assets/css/themes/<id>.css`）。

重新裁过的四张图：`assets/tmux-main.jpg`（1400×914，裁到窗口）、`assets/sa-marina.jpg`（1279×716，只留游戏画面）、`assets/sa-vision.jpg`（1461×822）、`assets/ed-routes.jpg`（1160×721，去掉白角）。它们覆盖了第一轮的同名文件。

## 第三轮（2026-12-23 21:20 之后）

Nicholas 的话：浅色版好看；深色版太平，要改；把这套配色做成一个博客主题；年度回顾默认用它，同时让读者能切回自己选的博客配色；详情页的深色版也偏平。他还问 Projects 页本身有没有样稿。

这一轮的改动：

- 深色版（`YearInReview.dc.html`、`ProjectDetail-lime-dark.dc.html`）加了层次：“2026” 放进荧光绿色块、数字栏和事实栏抬成一层面板、编号标签改成实心色块、截图加荧光绿错位阴影、卡片加深灰错位阴影、背景加细网格、结尾文章区单独成块。浅色版没动。
- 四张年度回顾和四张详情页的顶栏都加了配色开关：“2026 EDITION” 和 “YOUR THEME: SOFT GLASS”。在画布的 Play 里点开关会跳到对应的另一张画板。
- 新增 Projects 页本身的样稿，在画布第三页：`Projects-glass-light / glass-dark / lime-light / lime-dark.dc.html`。结构是：大标题、年度回顾入口、三个旗舰项目卡片、六个分类按钮、全部项目的列表（每行带技术和文章数）、归档入口。
- `ThemeSheet.dc.html` 第一行加了新主题的浅深两版。
- `theme-entry-draft.yaml`：这套配色写成主题条目的草稿，附需要额外写样式和改模板的地方。

## 第四轮（2026-12-23 21:27）

Nicholas 的话：之前的版式就挺好，不需要加阴影；主要是颜色的问题，不是要加更多元素。

- 第三轮给深色版加的色块、面板、错位阴影、细网格、实心标签全部撤掉，版式回到第二轮。
- 深色版只改颜色：底色从偏蓝的近黑换成墨绿（和浅色版同一个色相），卡片底、分隔线、次要文字都跟着带上绿调，四个大数字改成荧光绿。年度回顾、详情页、Projects 页的深色版一起改了。
- 新增 `YearInReview-alt-navy.dc.html`：同一版式的深蓝底备选，放在画布第二页最左边，供对比。
- 配色开关和 Projects 页样稿保留。

## 第五轮（2026-12-23 21:28）

Nicholas 的话：新的 Projects 页不错，喜欢分成 Featured 和 All projects，Featured 里的三个也好；再把 11ty Subspace Builder 和 skills 加进 Featured。

- Projects 页四张样稿的 Featured 现在是五个：上排两张大卡（tmux-agents、Project Stone Age），下排三张（EDControlRoom、11ty Subspace Builder、skills）。
- skills 没有截图，卡片上半部用文字面板代替：一个大的 19 加几个 skill 的名字。
- 这两个项目从 All projects 列表里移走，列表剩 9 行。

## 第六轮（2026-12-23 21:31）

Nicholas 的话：墨绿底和深蓝底都不太对，深色版的底色有点太深了；他也说不清想要什么，让多做几套试试。

画布新加第四页「深色版试色」：一张首屏并排的总览（DarkTries），加六套整页年度回顾（YearInReview-try-*）。版式不变，荧光绿不变，只换底色、卡片、分隔线和次要文字。

| 名字 | 底色 | 卡片 | 分隔线 | 次要文字 | 正文 |
| --- | --- | --- | --- | --- | --- |
| 1 苔绿 moss | #1B2814 | #25351C | #44583A | #BFCBAE | #F3F6EA |
| 2 橄榄 olive | #2B3421 | #36412A | #58674B | #C9D2B9 | #F5F7EE |
| 3 石墨 graphite | #23262B | #2E3238 | #4C525C | #C0C6CF | #F2F4F6 |
| 4 暖炭 charcoal | #2A2723 | #36322D | #5A5449 | #CEC7BA | #F6F3EC |
| 5 板岩蓝 slate | #1F2840 | #2A3453 | #46537B | #BCC6DE | #F1F4FA |
| 6 深青 teal | #133331 | #1C423F | #3B635E | #B5D0CC | #EEF6F4 |

每套的次要文字、正文和荧光绿在底色和卡片上的对比度都算过，不低于 4.5:1。详情页和 Projects 页的深色版还是墨绿底，等他选定再换。

## 第七轮（2026-12-23 21:38）

Nicholas 的话：石墨和暖炭都还不错。

画布新加第五页「石墨和暖炭：整套对比」：两套颜色各三张（YearInReview-fin-*、ProjectDetail-fin-*、Projects-fin-*），同一套颜色的三张互相有链接。颜色值见第六轮的表。他还没在两者之间定下来。

## 第八轮（2026-12-23 21:48）

Nicholas 的话：石墨。

默认的深色样稿换成石墨：YearInReview.dc.html、ProjectDetail-lime-dark.dc.html、Projects-lime-dark.dc.html，以及 ThemeSheet 第一行的深色格。DarkTries 左上角那格的标签改成“之前的：墨绿底”。theme-entry-draft.yaml 的深色一组同步改了。深蓝备选、六套试色和暖炭整套都留着没动。

## 第九轮（2026-12-23 21:50）

Nicholas 的话：石墨版的绿用得有点多，也有点太亮；绿放在最上面的 2026，其他文字的配色学浅色版。

默认深色样稿（YearInReview.dc.html、ProjectDetail-lime-dark、Projects-lime-dark、ThemeSheet 第一行）：accent 从 #C6F432 改成 #A9C379，四个大数字改用正文颜色，亮绿只剩 “2026”。新加 YearInReview-alt-block.dc.html：同样的安静配色，“2026” 是深色字放在亮绿色块上。深蓝备选挪到更左边。第五页的石墨和暖炭对比是改绿色之前的版本，没动。

## 第十轮（2026-12-23 21:54）

Nicholas 的话：亮绿的字。

默认深色样稿本来就是这一版，文件没有变；画布上只改了两张的标题（默认那张标成已定，色块版标成没选）。theme-entry-draft.yaml、proposals.md、HANDOVER.md 记下了这个决定。
