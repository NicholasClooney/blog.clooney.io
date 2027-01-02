---
title: "blog: I Never Set Out to Build a Distributed System"
date: "2027-01-02"
time: "14:32"
parent: "/timeline/2026-07-03-wip-edcontrolroom-and-elite-dangerous-tooling/"
tags:
  - published
  - elite-dangerous
  - ai
  - open-source
  - distributed-systems
  - product-engineering
  - edcontrolroom
---

I published [I Never Set Out to Build a Distributed System](/posts/edcontrolroom-distributed-system/), a follow-up to the EDControlRoom seven phases post. Updating my machines in the wrong order quietly lost data: a newer peer sent a kind of item the older hub didn't know, and the hub dropped it but still acknowledged it. A textbook distributed-systems bug, in a hobby project about space trucking. The post covers how EDControlRoom grew into a distributed system step by step, what its bugs look like now, and what I chose not to build so it stays small enough to live with.
