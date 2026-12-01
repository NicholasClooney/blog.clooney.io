---
title: "feature: tmux-agents v2.7.0 lets you pick a project and keep your place"
date: "2026-12-01"
time: "22:54"
parent: "/timeline/2026-10-01-shipped-tmux-agents/"
tags:
  - shipped
  - tmux-agents
  - tmux
  - ai-agents
  - tooling
  - workflow
---

I shipped [v2.7.0](https://github.com/TheClooneyCollection/tmux-agents/releases/tag/v2.7.0) of [tmux-agents](https://github.com/TheClooneyCollection/tmux-agents), so the web board now has a searchable project picker that lists projects needing attention first. The board view lives in the URL, so the browser's Back and Forward restore the project, the layout and the open mission. Prefix + a now shows hidden chain members in its default list, `tmux-ask` fails right away on a missing recipient or unfinished piped input, and Ctrl-C quits the terminal board quietly.
