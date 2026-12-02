---
title: "feature: tmux-agents v2.8.0 compares saved main sequences with live windows"
date: "2026-12-02"
time: "18:59"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v2.8.0](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v2.8.0) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), so `tmux-agents main-sequence diff` now checks a saved main-sequence configuration against the live session before anything changes. It compares window order, directories, main agents and resume IDs in aligned rows, marks missing, extra and mismatched windows, and suggests commands for known resume differences. With `--json` it returns structured results and exit codes that tell matches, differences and errors apart.
