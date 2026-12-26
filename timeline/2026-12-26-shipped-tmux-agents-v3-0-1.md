---
title: "fix: tmux-agents v3.0.1 finds wrapped agents and delivers to MCP-only agents"
date: "2026-12-26"
time: "08:19"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v3.0.1](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v3.0.1) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), a patch for the experimental `run`, `mcp` and `attach` commands from v3.0.0. Live wrapped agents now show up in agent lists, peer results and snapshots, and their working status is reported more reliably, with fewer false positives for Claude. `tmux-ask` can now reach agents that only connect over MCP, with clearer connection and identity errors. `tmux-peek` previews lose their extra blank rows, and `tmux-peers` answers faster when no wrappers are running.
