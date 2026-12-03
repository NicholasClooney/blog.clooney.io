---
title: "feature: tmux-agents v2.9.0 adds mission send and a per-project base branch"
date: "2026-12-03"
time: "16:23"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v2.9.0](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v2.9.0) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), which makes `tmux-agents mission send` the single entry point for chain tasks: it starts or replaces an interface, or opens a sub-mission once the helper limit is reached. Each project can now set its own chain base branch for dispatch, landing and the board's Git views, and mission landings can be batched without waiting on CI for each one. Agents and chains also start from outside tmux now, the web board shows loading and retry states, and two new skills, `tmux-agents-roles` and `tmux-agents-contribute`, ship alongside every bundled skill now installing for Claude.
