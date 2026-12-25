---
title: "feature: tmux-agents v3.0.0 moves to a Python core with persistent mailboxes"
date: "2026-12-25"
time: "14:27"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v3.0.0](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v3.0.0) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), which rebuilds it on a Python core with a shared registry and persistent mailboxes, so queued messages survive restarts and existing queues migrate automatically. Perl is no longer required, only Python 3.9 or later. Agents can now run outside tmux too: `tmux-agents mcp` polls an inbox, `tmux-agents run` delivers messages in the foreground, and `tmux-agents attach` watches a wrapped agent through a built-in terminal emulator. Those three are experimental for now. The terminal board also opens straight on running work in the current project.
