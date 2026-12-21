---
title: "feature: tmux-agents v2.11.0 starts chains in the current pane and keeps global tmux hooks"
date: "2026-12-21"
time: "14:10"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v2.11.0](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v2.11.0) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), which starts an agent chain in the current pane and lets me preview saved profiles in a picker before choosing one. Project hooks are now installed globally, so my own global tmux hooks keep firing in project sessions. A `name=NAME` setting in a main-sequence row gives main that exact name in both tmux-agents and Claude, and web board requests now share cached snapshots under load. The release also tightens hook and role override tests and rebalances the CI shards.
