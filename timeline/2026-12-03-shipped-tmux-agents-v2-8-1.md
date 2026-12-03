---
title: "feature: tmux-agents v2.8.1 makes main the stable branch"
date: "2026-12-03"
time: "10:58"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v2.8.1](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v2.8.1) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), a docs-only release that changes how the branches are meant to be used. `main` now always points at the latest stable release, while ongoing development moves to `dev`, so pull requests branch from and target `dev`. Push CI runs on both branches.
