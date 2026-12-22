---
title: "skill: Check that a new app really comes from its vendor before installing"
date: "2026-12-22"
time: "04:46"
parent: "/timeline/2026-11-14-shipped-skills-v1-0-0/"
tags:
  - shipped
  - ai
  - skills
  - workflow
---

I added [`vet-app-install`](https://github.com/TheClooneyCollection/skills/tree/main/skills/vet-app-install) to my [skills](https://github.com/TheClooneyCollection/skills) in [b4c7b18](https://github.com/TheClooneyCollection/skills/commit/b4c7b18). I don't want agents taking risks when they install something new, and I want it confirmed that the thing really comes from the vendor. So before an agent installs or runs a new app, CLI or package, it checks the publisher (the vendor's own domain or a verified GitHub org), the brew cask or formula and its sha256, and the macOS signature and notarization. If any step fails, it stops.

{% github "https://github.com/TheClooneyCollection/skills/blob/main/skills/vet-app-install/SKILL.md" %}
