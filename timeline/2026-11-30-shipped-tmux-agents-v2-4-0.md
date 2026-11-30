---
title: "feature: tmux-agents v2.4.0 restores the workspace and follows active work"
date: "2026-11-30"
time: "22:36"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v2.4.0](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v2.4.0) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), saving and restoring project window order and current main conversations. Terminal and web boards keep active workers under their done or idle parent, and pressing the active view key again returns to the previous view. Relaunched parents can dismiss helpers left by their earlier same-named instance. Configured roles launch directly with commands such as `tmux-agents start main`.
