---
title: "skill: Find what is eating my performance and get agents to clean up after themselves"
date: "2026-12-26"
time: "09:27"
parent: "/timeline/2026-11-14-shipped-skills-v1-0-0/"
tags:
  - shipped
  - ai
  - skills
  - workflow
---

I added [`collaborated-machine-cleanup`](https://github.com/TheClooneyCollection/skills/tree/main/skills/collaborated-machine-cleanup) to my [skills](https://github.com/TheClooneyCollection/skills) in [48b5c63](https://github.com/TheClooneyCollection/skills/commit/48b5c63). When the fan gets loud or the machine slows down, my question is always "what is eating my performance?", and the answer is usually agents left running across my tmux projects. So the skill measures what is heavy: it sums up CPU and memory with a script and maps each Claude and Codex process to its tmux pane. Then it asks each project's main agent to wrap up and dismiss its own agents whose work has landed, and reports the process count, memory and swap before and after.

{% github "https://github.com/TheClooneyCollection/skills/blob/main/skills/collaborated-machine-cleanup/SKILL.md" %}
