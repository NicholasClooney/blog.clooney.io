---
title: "I Never Set Out to Build a Distributed System"
date: 2027-01-02
time: "14:32"
tags:
  - elite-dangerous
  - ai
  - open-source
  - distributed-systems
  - product-engineering
  - edcontrolroom
excerpt: |
  EDControlRoom is the little helper I built so I could press fewer menu keys while trading in Elite Dangerous on my Mac.

  In November I found out that updating my machines in the wrong order could quietly lose data. Nothing crashed. Nothing complained. Some of what my gaming PC had learned just never made it into the Mac’s database.
---

EDControlRoom is the little helper I built so I could press fewer menu keys while trading in Elite Dangerous on my Mac.

In November I found out that updating my machines in the wrong order could quietly lose data. Nothing crashed. Nothing complained. Some of what my gaming PC had learned just never made it into the Mac’s database.

The newer copy on the PC had started sending a kind of data the older copy on the Mac didn’t know yet. The Mac treated it as broken, dropped it, and told the PC “got it”. So the PC deleted its own copy.

That is a textbook distributed-systems bug: two machines on different versions, and a message that was acknowledged but never kept. Which was a strange thing to find in a hobby project about space trucking. 🚀

I never set out to build a distributed system. But step by step, that is what EDControlRoom turned into. This post is about how that happened, what the bugs look like once it grows into one, and what I chose not to build so it stays small enough to live with.

[[toc]]

## The short version of how we got here

I told the full story in [I Just Wanted Smoother Trade Runs on My Mac. It Escalated FAST.](/posts/edcontrolroom-seven-phases/), so here is the one-paragraph recap.

EDControlRoom began in May 2026 as a single terminal app sitting next to the game on my Mac. In June it split into a server and clients, because I wanted to use it from any of my devices, mobile/tablet/laptop. In July we got a new web client. In November I got tired of having three tabs for three machines, so one instance became the **hub** and the others became **peers**. A few days later a small server started listening to the community market feed and publishing a snapshot every hour, so a fresh install has routes to show within seconds.

Every step was a reasonable answer to a small annoyance. None of them was “let’s build a distributed system together”.

## What it looks like now

```text
            community market feed (EDDN)
                 |                |
                 v                |
           a small VPS            |
        (listens all day)         |
                 |                |
        hourly public snapshot    |
                 |                |
                 v                v
   +-----------------------------------+
   |         HUB (my Mac)              |
   |  market database, haul history,   |
   |  every journal event, the pages   |
   +-----------------------------------+
        ^        |            ^
  facts |        | commands   | one tab
        |        v            |
   +----------------+    +----------+
   | PEER           |    | browsers |
   | Windows VR PC  |    | phone,   |
   | (presses keys) |    | laptop   |
   +----------------+    +----------+
```

At home, a hub on my Mac sits in the middle. Peers, such as my Windows gaming PC that actually presses the keys in the game, connect to it. Every browser in the house opens one tab, the hub’s.

Out on the internet there is a second star. A small VPS listens to the market feed around the clock and publishes an hourly snapshot to public storage (free tier R2 on Cloudflare). Every EDControlRoom install, mine and anyone else’s, checks it at startup and downloads it when its own data is thin or stale.

## The textbook, by accident

Once I had the word for it, I went through the feature list and kept finding chapters from a distributed-systems textbook. We had built each one because something annoyed me that week.

- **Service discovery.** Typing an address into a config file on every machine got old. Now the hub announces itself on the local network and peers find it.
- **Data ownership.** The game’s journal and the key presses stay on the machine the game runs on. The market database and the haul history live on the hub. Every piece of data has exactly one home.
- **Remote commands, relayed.** When I tap “undock” on my phone, the request goes to the hub, and the hub passes it to the right peer. The phone never talks to the gaming PC directly.
- **An outbox, at-least-once delivery, and dedupe.** A peer puts everything it learns into a local queue and removes an item only when the hub confirms it has stored it. If the hub is off, the queue grows and drains later. That means the same item can arrive twice, so the hub stores things in a way that makes a repeat harmless.
- **Newest wins.** Market prices reach the hub from three places: the live feed, the hourly snapshot, and the stations my own ships dock at. They can disagree. The rule is simple: the most recent observation of a market wins, wherever it came from.
- **Versioning.** Peers and hub exchange their identity and version when they connect, and a request the other side doesn't know gets a clear “unknown request” answer instead of silently doing the wrong thing, because I never update every machine at the same moment. The snapshot carries a schema version, so an older install can say “this is too new for me, please update” and carry on with what it has.
- **One operator at a time.** Several browsers can watch. Only one gets to drive the ship. That one was obvious the first time two tabs disagreed about what the ship should do next.

I didn’t look any of these up first. I asked my agents for the behaviour I wanted, and the textbook answer is usually what the behaviour requires.

## The bugs are distributed-systems bugs too

Every one of these bugs came from two machines, or two processes, disagreeing about time, version or ownership. That is what made me stop calling it a web app.

### Version skew: the item nobody kept

The one from the top of this post. Every peer keeps an outbox and removes an item only once the hub acknowledges it. That works as long as both sides agree on what the items are.

The hub has one special case: data that can never be stored, such as a malformed entry. It logs it, drops it, and still acknowledges it, so the peer doesn’t resend it forever. Then a peer got an update first and started sending a new kind of item. The older hub didn’t recognise it and put it down that same path. The peer saw the acknowledgement and deleted its copy. Nothing crashed, and nothing was resent, because each side thought it had done the right thing.

The fix was to tell two kinds of “no” apart. Broken data is still dropped for good. A kind the hub doesn’t know yet now gets a “not yet”: the item stays in the peer’s outbox and goes up again once the hub is updated.

### Partial failure: the deploy that met the updater

The VPS had an old auto-updater running on a timer. One day it fired in the middle of a new deploy. Two processes were changing the same installation at the same time, and between them they dropped a dependency. Nothing was wrong with either one alone.

The fix was the oldest one in the book: a lock, so only one of them can touch the installation at a time.

### Who owns this data?

This one is quieter, and it’s more of a rule than a single bug. When the hub is showing a peer’s page, it is tempting to ask the peer for everything. But every question sent across the network is a question that can time out, arrive late, or get a stale answer.

So the rule is: **if the hub already has the data, the hub answers.** The trip time estimate for my gaming PC’s ship is worked out on the hub, from data the peer sent up earlier, without asking the peer anything. The hub only asks a peer for what exists on that peer alone.

## What I deliberately did not build

This is the section I’m happiest with.

There is no consensus protocol. There is no leader election. There is no multi-master replication, where two machines both accept writes to the same data and sort it out afterwards.

There is one hub. Every piece of data has one owner. If the hub is off, peers keep flying and keep queueing, and a peer’s own pages say “Hub … is unreachable” wherever they need hub data. Nobody gets promoted. When I turn the hub back on, the peers reconnect by themselves and send what they queued.

That sounds like a limitation, and it is one. It is also the reason a hobby project built in the evenings can be a distributed system at all. Almost all of the really hard problems in this field come from having more than one source of truth. I have a star topology and a rule about who owns what, and I get to skip the hardest chapters.

It’s the same idea I ended the last post on: keep the data in one place. Back then I meant it as a convenience. It has turned out to be one of the main reasons this stays manageable.

## Naming it helped

For months I thought of EDControlRoom as “a web app with a few helpers”. The trouble with that picture is that it makes the bugs above look like random bad luck. A lost item looks like a flaky network.

Once I called it what it is, the same bugs became a known category with known answers. Tell “never” apart from “not yet”. Decide who owns each piece of data. Assume two things will run at once. Assume the other side is on a different version.

It matters even more because of how I build. My agents write almost all of the code, and an agent working on one page doesn’t naturally see the whole star. Left alone, it will happily add “just ask the peer” or “just reject what you don’t recognise”, and bring one of these bugs back in. So I’ve written the architecture down properly, in [one page the agents read first](https://github.com/TheClooneyCollection/EDControlRoom/blob/main/docs/architecture/nodes-and-data.md): which node owns which data, which way each kind of message flows, and the rules that follow.

## One last thing

Nobody sat down and designed this. I wanted a second screen, then a phone, then one tab instead of three, then routes on a fresh install. Each answer added a machine or a message, and one day I noticed the bugs I was fixing were textbook distributed-systems bugs.

If you’re building something that talks to a second copy of itself, you’re probably closer to this than you think. My advice, for what it’s worth: say the words “distributed system” out loud early, pick one owner for every piece of data, and be proud of the hard parts you decided not to build.

If that sounds like your kind of thing:

- **Read the origin story**: [the seven phases](/posts/edcontrolroom-seven-phases/).
- **Try it.** The [README](https://github.com/TheClooneyCollection/EDControlRoom) gets you going in three commands.
- **Say hi** on the [Discord](https://discord.gg/73YSUBhfRG).

o7
