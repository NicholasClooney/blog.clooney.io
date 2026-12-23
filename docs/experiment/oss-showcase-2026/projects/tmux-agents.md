# tmux-agents

- 层级：旗舰
- 一句话：在 tmux 里指挥一队 coding agent 干活：你只跟一个 main agent 说话，其余的对话随时能看、能接管。
- 仓库：https://github.com/TheClooneyCollection/tmux-agents
- 建仓：2026-10-01；最后提交：2026-12-23；star：2（2026-12-23）
- 语言：Shell (Bash)；许可证：MIT
- 版本 / 发布：CHANGELOG：v1.0.0 2026-10-01 → v2.0.0 2026-11-28 → v2.11.0 2026-12-21，共 57 个带版本号的条目。
- 现在的博客 Projects 页：在，但文字还是 v1 的说法（子 agent 窗口、tmux-ask），没提 mission 团队和看板；配图也是 v1 的。

## 它做什么

main agent 把目标拆成 mission，按角色派给 helper（Claude、Codex 等）；任务看板实时显示谁在干、谁在等你；每个 agent 都跑在真实的 tmux pane 里，可以预览、打开、纠正；状态存成普通文件，另有只读的手机网页看板。

## 技术栈

- Bash
- tmux 3.2+
- fzf
- Claude Code
- Codex
- Agent Skills
- Tailscale（手机看板，可选）

## 吸引人的点

- 不到三个月发了 57 个版本：v1.0.0（10月1日）到 v2.11.0（12月21日）
- v2.0.0（11月28日）从“子 agent 不消失”升级成“mission 团队 + 实时看板”
- 安装方式是让你的 agent 自己读 setup skill 来装
- 按角色选模型：贵的规划、便宜的盯 CI，省成本

## 截图和素材

- repo: docs/shots/main-driving-four-missions.png（主图：main 对话 + 看板 + shell，2000×1354，不是 LFS，可直接取）
- repo: docs/mission-board.png
- repo: docs/web-board-phone.png（手机看板）
- repo: docs/brand/aurora-header-light.png / aurora-header-dark.png（品牌头图）
- blog: /assets/images/projects/tmux-agents-list.png（v1 时期的 agent 列表，已过时）

## 可以引流的博客内容

- 2026-10-02 [Your Sub-Agents Shouldn't Disappear: Meet tmux-agents](https://blog.clooney.io/posts/meet-tmux-agents/)
- 2026-10-02 [Messy Chat with Your Agents? You Just Need One More. Really.](https://blog.clooney.io/posts/the-agent-that-only-talks-to-me/)
- 2026-10-02 [I Gave My Coding Agents a Shared Worktree Pool](https://blog.clooney.io/posts/i-gave-my-coding-agents-a-shared-worktree-pool/)
- 2026-10-04 [How To Move Fast and NOT Break Things with AI](https://blog.clooney.io/posts/move-fast-and-not-break-things-with-ai/)
- 2026-10-12 [Start the Chain: My Three-Agent Setup Is Now One Command](https://blog.clooney.io/posts/start-the-chain/)
- 2026-11-12 [The Two Extremes of AI-Assisted Engineering: Fast and Furious, vs. Slow and Careful](https://blog.clooney.io/posts/the-two-extremes-of-ai-assisted-engineering/)
- 时间线：https://blog.clooney.io/timeline/tmux-agents/（页面显示 59 条）

## 备注

时间线 12月9日 v2.10.0 提到“a website”，我没找到它的公开地址，需要你确认要不要放。
