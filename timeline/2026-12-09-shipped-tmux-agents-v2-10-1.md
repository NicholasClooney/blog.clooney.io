---
title: "fix: tmux-agents v2.10.1 keeps open board dossiers visible during refresh"
date: "2026-12-09"
time: "14:43"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v2.10.1](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v2.10.1) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), fixing open mission dossiers disappearing while the web board refreshes or validates their data. The current dossier stays visible while fresh data arrives, with scroll position and focus preserved; it closes only when the mission is no longer available.
