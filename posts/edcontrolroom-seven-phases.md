---
title: "I Just Wanted Smoother Trade Runs on My Mac. It Escalated FAST."
date: 2026-12-24
time: "23:30"
tags:
  - elite-dangerous
  - ai
  - open-source
  - python
  - product-engineering
  - edcontrolroom
excerpt: |
  All I wanted was fewer menus. Less than three months of building later I had a small data platform, 1,500+ tests, 1,100+ commits and 52 releases. The agents wrote the code and I rarely read it. What I kept for myself was the shape of the big picture and the guiding principles, and that's the part that held up over time. Now, a friend is building their own features on top of this strong foundation.
---

All I wanted was fewer menus. Less than three months of building later I had a small data platform, 1,500+ tests, 1,100+ commits and 52 releases. The agents wrote the code and I *rarely* read it. What I kept for myself was the shape of the big picture and the guiding principles, and that's the part that held up over time. Now, a friend is building their own features on top of this strong foundation.

Here’s how it escalated, starting with **the why**.

I love hauling in Elite Dangerous. Think of it as the space/sci-fi version of Truck Simulator.

Buy at station A, fly to station B, sell, buy something else, fly back to A, sell again. And I love flying the ship. That's why EDControlRoom was never meant to be an autopilot. 🚀

But I *hated* the game loop near the stations. It revolves mostly around in-game menus that just take you out of the game, out of the immersion.

EDControlRoom is the solution. It's my control room for traders and haulers: a web app on my home network that knows the markets, ranks the routes, remembers every haul, connects every machine I play on, and "helps" with the near-station in-game menus. It started on 25 May 2026 as a way to get smoother play on my Mac.

The best part isn’t any one feature. It’s that the whole thing grew one step at a time, and each step stood on the one before it. This post tells that story. It’s long, so here’s a map: pick the part you came for.

## Contents

1. **[What it is today](#1.-what-it-is-today).** The quick tour: what it does and how the pieces fit together.
2. **[The seven phases at a glance](#2.-the-seven-phases-at-a-glance).** The whole story in one table.
3. **[How I work with my agents](#3.-how-i-work-with-my-agents).** Fast and furious, but the architecture is mine. Start here if you’re thinking about working with me.
4. **[Others can build on it](#4.-others-can-build-on-it).** How a friend built Wayfinder and Standings on top.
5. **[Every step stood on the last](#5.-every-step-stood-on-the-last).** The engineering story, phase by phase. For engineers.
6. **[What I’d change if I started again](#6.-what-i%E2%80%99d-change-if-i-started-again).** The UI, and the React question.
7. **[For players](#7.-for-players%3A-what-it-can-do-for-you-today).** What it can do for you today.

**Short on time?** Read [phase 7](#phase-7%3A-v2.0.0%2C-web-only-(2-december%2C-1-day)) in section 5, the v2.0.0 clean-up. It’s the clearest example in this project of the engineering judgment I keep for myself: after months of fast and furious, deciding it was time to stop adding features, tidy up the codebase, and retire the terminal UI that v1.0.0 had been.

## 1. What it is today

EDControlRoom is a control room for Elite Dangerous traders and haulers that you open in a browser, on any device on your network.

Every machine I play on (my gaming PC, my MacBook, my Steam Deck) runs a copy next to the game. Each copy reads the game’s journal, so it always knows where the ship is, what’s in the hold and what just happened. One of them is the **hub**. The hub owns the data: a local market database fed by the community’s live EDDN feed (about 250 MB for 30,000+ markets), every journal event from every machine, and every haul I’ve ever flown. The others are **peers**: they send everything they learn up to the hub, and the hub can watch and drive any of them. Then any browser on the network, my phone, a laptop, even a Vision Pro headset in the middle of a VR session, opens just one tab, the hub’s, and sees all of it.

<figure>
  <img src="/assets/images/edcontrolroom-seven-phases/edcontrolroom-hub.svg" alt="One hub owns the data, and every machine and browser shares it" style="display: block; width: 100%; height: auto;" />
  <figcaption style="text-align: center;">One hub owns the data. Every machine sends what it learns up to it, and any browser on the network sees all of it.</figcaption>
</figure>

On top of that data sit the things I actually use: round trips ranked by profit per hour, the best deal between any two markets, haul history by route, commodity and ship, voice callouts, and a one-tap button board. There’s an optional assisted haul loop too, but it can get you into trouble with Frontier’s Terms of Use. That’s why we built **Track only**: it counts the trips you fly and trade by hand without sending a single key, so it stays within the terms for anyone who doesn’t want that risk.

<figure>
  <img src="/assets/images/edcontrolroom-seven-phases/routes.jpg" alt="The Routes page: round trips from live EDDN data, ranked by profit per hour" style="display: block; width: 100%; height: auto;" />
  <figcaption style="text-align: center;">The Routes page: round trips from the live EDDN feed, ranked by profit per hour.</figcaption>
</figure>

Under the hood it’s about 42,000 lines of Python, 12,000 lines of plain JavaScript, HTML and CSS with no build step, and about 1,500 tests. It runs on macOS, Windows and Linux, it’s MIT licensed, and it’s [on GitHub](https://github.com/TheClooneyCollection/EDControlRoom).

## 2. The seven phases at a glance

Seven phases across two months and a bit more, and each one used what the one before it built. The short version: I built the plumbing in June, then everything from July onwards was a new thing standing on old plumbing.

| # | Phase | When | What it added | Built on |
| --- | --- | --- | --- | --- |
| 1 | A Mac-first base | 25 May – 5 Jun | Native macOS key input, a journal watcher, the first routines | Ideas from an older Windows autopilot, mostly rewritten |
| 2 | The terminal Control Room | 6 – 18 Jun | A terminal UI, the haul loop, Windows support; v1.0.0 on 7 Jun | Phase 1’s input layer and journal events |
| 3 | Laying the foundation, twice | 15 Jun – 1 Jul | A client-server protocol (v1.12.0), then one shared data stream for every client (v1.17.0) | Phase 2’s routines |
| 4 | The web | 4 – 14 Jul | The haul web page, multi-leg hauls, neutron routes; v1.22.0 | Phase 3’s data stream |
| 5 | Back in November: breadth and the Hub | 5 – 12 Nov | Linux and Steam Deck, voice, a button board, EDDN routes, then the Hub in one day | Phase 3’s protocol and stream, phase 4’s web |
| 6 | A data platform of its own | 13 Nov – 1 Dec | A store of every journal event, per-ship trip times, hosted market snapshots, route recommendations | Phase 5’s EDDN database and Hub |
| 7 | v2.0.0: web only | 2 Dec | Lint and type checks, a split-up server, the terminal UI retired | Everything above |

Between phases 4 and 5 there’s a gap of almost four months: I went on holiday and got busy with other things. Coming back after that was easy, which says something about phase 3. And from 4 December, my friend started building Wayfinder on top of all seven (section 4).

## 3. How I work with my agents

EDControlRoom sits firmly at the fast and furious end of [the spectrum I wrote about in November](/posts/the-two-extremes-of-ai-assisted-engineering/). Engineering quality was never its main focus. The agents write the code and the tests, and I rarely read what they write.

What I do instead is talk about the product. I tell the agent what I want, look at what it built, and tell it where the gap is. Then we go again. Most of those 1,143 commits came out of that loop.

But every so often I step back and have a different conversation. Not “add this button”, but “what structure should this codebase have?” What does the server own? What is a client allowed to do? What shape should the data take? Those conversations are where the big moves in section 5 came from: the client-server split, the shared data stream, the Hub. I don’t decide every line. I decide the shape.

The agents also keep the project’s memory, so the fast loop doesn’t turn into chaos:

- **Plans before big changes.** 31 numbered plans, from the first Mac input work to the v2.0.0 clean-up.
- **Research before big decisions.** 12 numbered research notes, for questions like “Inara, Ardent or our own EDDN feed?” and “should the web app move to React?”
- **A log of every session.** Close to 500 iteration logs, so the next session starts from what the last one learned.
- **A fast test suite with a time budget.** Since late June every test has a time budget, and CI fails the build if the suite gets slow. Around 1,500 tests run in about a second.
- **CI that tells me when it breaks**, with failures posted to Discord.

So it’s fast, but it isn’t careless. The speed comes from not reviewing every line. The safety comes from the plans, the notes, the tests, and from me owning the architecture.

## 4. Others can build on it

Two days after v2.0.0, a good friend of mine started building on EDControlRoom, and they didn’t have to start from scratch.

My friend wanted mission planning: take every mission you’ve accepted, and work out the order to fly them in and the route between them. That became **Wayfinder** (first commit on 4 December). Then came **Standings**, one page for your faction reputation, ranks and system permits (15 December), and **sourcing**, which plans the missions where you have to go and find the goods yourself, plus the next trade leg after each one (23 December).

What they needed was already there:

- **The journal event store** knew which missions they had and what had just happened.
- **The market database** knew where to buy and sell along the way.
- **The command channel** from the Hub could already send routes and routines to any machine.
- **The web app** gave them somewhere to put a new page without a build step.

So with the help of AI, a feature my friend had been wanting turned out to be easy to build. Seventeen commits so far, all theirs.

<figure>
  <img src="/assets/images/edcontrolroom-seven-phases/wayfinder.jpg" alt="Wayfinder, built by my friend on top of EDControlRoom: an ordered route for the missions you have accepted" style="display: block; width: 100%; height: auto;" />
  <figcaption style="text-align: center;">Wayfinder, my friend’s mission planner, built on the event store, the market database and the Hub’s command channel.</figcaption>
</figure>

This is the part I’m proudest of. Building something for yourself is fun. Seeing someone else pick it up and find that the pieces they need are already there feels like the real test of whether the foundation was any good.

If you’re reading this as someone who might want to work with me: I choose how I build based on the constraints. Fast and furious works well for personal projects and fast prototyping. I can also lean to the other end of AI-assisted engineering: attentive and meticulous, making every small decision myself and letting the AI be more of a helper. And anything in between.

## 5. Every step stood on the last

This is the engineering story. For each phase: what was bothering me at the time, what was already in place, and how long it took.

### Phase 1: a Mac-first base (25 May – 5 June, 3 days of work)

**The pain.** I really enjoy flying and hauling. What I don’t enjoy is the busy loop around the stations: navigating through lots of menus, with lots of keyboard smashing, at every single stop. That’s why I wanted this at the very beginning. I play Elite Dangerous on my Mac, through CrossOver, so I wanted a system that worked there. There was an older autopilot for Windows out there, and we read its code. It did shape some of our thinking, and the project still credits that original autopilot work by SKai2. But most of EDControlRoom was written fresh, for the Mac, rather than ported.

**What was there.** Nothing of ours yet. Just the game, and its journal: a log file the game writes as you play, one event per line.

**How long.** Three days, with a week off in between. The first commit, “a new beginning”, landed on 25 May. The trickiest part was getting keys into the game at all. The first approach couldn’t reach the flight controls, so on day two we switched to posting key events through macOS’s own Quartz event system. A journal watcher and the first routine followed on 5 June.

### Phase 2: the terminal Control Room (6 – 18 June, 13 days)

**The pain.** I wanted to see the ship’s status live and send it simple routines (dock, undock, jump, buy, sell), and I wanted the trade runs I love to be less fiddly. Not an autopilot. I enjoy flying the ship far too much for that.

**What was there.** Phase 1’s key input and the journal events.

**How long.** v1.0.0 shipped on 7 June, two weeks after the first commit: a terminal UI with live ship status and the haul loop. Then eleven releases in four days, and Windows support on 8 June. On 10 June it got the name it has now: EDControlRoom, not “autopilot”.

<figure>
  <a href="https://www.youtube.com/live/YKbz7xtc22Q?t=6014s"><img src="/assets/images/edcontrolroom-seven-phases/haul-vr.jpg" alt="Hauling in VR with the terminal Control Room open in the cockpit, click to watch the live stream on YouTube" style="display: block; width: 100%; height: auto;" /></a>
  <figcaption style="text-align: center;">The terminal Control Room from phase 2, open in the cockpit while I haul in VR. Tap the picture to watch it handle a station cycle on the live stream.</figcaption>
</figure>

### Phase 3: laying the foundation, twice (15 June – 1 July, about 2 weeks)

**The pain.** I was using the terminal UI, but the game runs full screen, and EDControlRoom works by sending key presses, so the game has to stay in the foreground for it to work. That meant I couldn’t use EDControlRoom and the game at the same time. And poor me, I only had one laptop screen. 🥲

My first fix was inside the terminal UI itself: an instant mode and a delayed mode. With the delay on, I could type a command on the laptop and then switch back to the game quickly, and I mean quickly, so the keys landed in the game. It worked, but it kept bothering me, and that bother is what led to everything that came next. So I started using my other laptop, a MacBook Air, as a second monitor: my actual control room for the game. That worked too, but it just wasn’t very convenient. What I really wanted was a single interface I could open on any device I liked.

That was the push to move away from a single app and split it into a server that sits next to the game and clients that just do the presenting. The client could have been a native app or a web app. The web made more sense: every kind of device can open a web page, and we had no real need for a native app. It also suited my friend, who plays on Windows, where I wasn’t sure how well a terminal app would work. And I thought it was simply the better architectural decision anyway.

**What was there.** Phase 2’s routines, which became the things the server runs.

**How long.** Two rounds. We wrote the client-server protocol down as a document first, on 15 June, and v1.12.0 shipped the split on 19 June: a server next to the game, clients talking to it over REST and WebSocket. The first browser client appeared the same day. Then, on 30 June, we planned and built the second round in one day (52 commits): a view model for every panel, and one stream of data from the server that every client draws from. That was v1.17.0 on 1 July.

### Phase 4: the web (4 – 14 July, 11 days)

**The pain.** None, really. This was the payoff.

**What was there.** After those two rounds we had a core, a backend and one data stream. A web front end was just another client.

**How long.** The haul web page was wired to the backend on 4 July. Multi-leg hauls followed the next day, then station travel assist, then neutron-star routes from Spansh in v1.22.0 on 14 July. From here on, the web slowly took over from the terminal.

<figure>
  <img src="/assets/images/edcontrolroom-seven-phases/two-way-haul.jpg" alt="The two-way haul page: the haul loop, its steps and the session stats in the browser" style="display: block; width: 100%; height: auto;" />
  <figcaption style="text-align: center;">The two-way haul page, the payoff of phase 4: the haul loop’s steps and the session stats, in the browser.</figcaption>
</figure>

Then I went on holiday and got busy with other things. Almost four months passed with no code at all, just a round of README work in September.

### Phase 5: back in November, breadth and the Hub (5 – 12 November, 8 days)

**The pain.** Two of them. First, I’d been playing on a Steam Deck for a while, so Linux support needed to be better. Second, I have a gaming PC, a MacBook and a Steam Deck, and I was running EDControlRoom on more than one at a time. Sometimes the other device was awkward to reach. Sometimes I just wanted to control several from one place. And I had three tabs open, all called EDControlRoom, and had to read the IP address to know which one was my MacBook and which was my Windows PC. So I thought to myself, why three tabs? Why not one tab, where I pick which machine to control?

**What was there.** Everything from June: the server-client architecture, the data stream, and a way to send commands. **The Hub didn’t need new plumbing.** It needed the old plumbing pointed somewhere new.

**How long.** Linux and Steam Deck input landed on 8 November, a web button board on 9 November, and trade routes from the live EDDN market feed on 10 November.

<figure>
  <img src="/assets/images/edcontrolroom-seven-phases/controls.jpg" alt="The Controls page: one-tap flight and nav routines, plus the voice settings" style="display: block; width: 100%; height: auto;" />
  <figcaption style="text-align: center;">The Controls page, home of the button board from 9 November: one tap to dock, undock or jump, plus the voice settings.</figcaption>
</figure>

Then the Hub: three roles (hub, peer and standalone), with the hub owning the data and peers sending everything they learn up to it. All eight steps of the plan were built and tested with a Mac hub and a Windows peer on one day, 11 November: 114 commits and six releases. 🤯

The same day brought Track only, a README that leads with market intelligence, and a new logo. The next day we removed the old screen-capture pipeline the autopilot idea had needed, and renamed the code package to match the project.

And here’s the part I think is *genius*. The database came first, on 10 November, but the Hub followed the very next day. That solved a problem I would otherwise have had: needing the database on every machine, even though it’s the same database. Without the Hub, each machine would keep and update its own copy of the same markets. With it, my whole home network needs only **one copy of the database**. The hub keeps it and listens to EDDN, the peers just send what they see up to the hub, and every page on every machine reads from that one copy.

### Phase 6: a data platform of its own (13 November – 1 December, about 3 weeks)

**The pain.** For trade routes I’d been using a website called Inara, fetching its best trades with a headless browser. I wanted my own database, so I could do the maths myself. And I have my own travel data, so I could estimate trip times more precisely than any website could. And I get to watch the estimates update with my own data!

**What was there.** Phase 5’s local EDDN market database, and the Hub to collect journal events from every machine.

**How long.** The core took three days. On 13 November the hub started keeping every journal event from every machine, and fitting trip times per ship from them. Hosted market snapshots followed on 15 November: a small server listens to EDDN and publishes a fresh snapshot every hour, so a new install has routes to show within seconds. Route recommendations came the same day. The rest followed over the next two weeks: the cheapest markets and nearest station services, fleet carrier management, and import and export for the market database.

The timing was lucky. Right around then, Inara started asking my headless browser to verify it was human. By then we had our own database, so we didn’t need Inara any more. Today every route recommendation and market snapshot is worked out inside EDControlRoom itself. That one still makes me smile. 🥹

### Phase 7: v2.0.0, web only (2 December, 1 day)

**The pain.** The codebase had grown fast, and the server had become one very large file. It was time to tidy up, and to stop keeping two front ends alive.

**What was there.** All six phases above. The web had been doing everything the terminal did, and more, for months.

**How long.** One day, 65 commits. We formatted the whole repository and put lint into CI, split the server into modules by area, added type checks on the smallest modules, and moved shared web code into ES modules. Then we retired the terminal UI. Running EDControlRoom with no arguments now just starts the local web server.

There’s a nice irony in that. The thing v1.0.0 was, a terminal Control Room, is gone. What survived from June is the protocol and the data stream underneath it. The foundation outlived the first product.

And two days later, my friend started building Wayfinder on top of it.

## 6. What I’d change if I started again

Honestly, not much. I think this project landed in just the right place, and I haven’t yet paid for a decision in a way that really hurt. But if I started again tomorrow, I’d think harder about two things.

**The interface.** It works, and it’s grown a lot of pages. But it grew one feature at a time, and it looks like it. I’d like it to be properly designed, as one thing.

**The stack.** Today it’s almost all Python and HTML, with a little generation here and there, so it isn’t completely plain HTML either. The big upside is that one command and the whole site is served. There’s nothing to bundle. Sometimes I wonder whether I should have started with React and TypeScript. That would mean setting up a whole build chain, though honestly that’s easy enough too. And moving from Python to TypeScript would mean a Node server, which is just as easy to run.

We actually asked this question properly on 2 December, as part of the v2.0.0 clean-up. The agent’s research note looked at three paths: tidy up what we have with shared ES modules and CSS, add a small no-build library like Preact, or move to Vite with React. It recommended against React and a build step at this size. The main reason was that a build would need Node on the hub *and on every peer*, and break the simple “git pull and run” that peers rely on. So we tidied up instead.

That was the right call for the project as it is. If I were starting from nothing, knowing the interface would end up this big, I’d want to weigh it again from day one.

## 7. For players: what it can do for you today

If you trade or haul in Elite Dangerous, here’s what you get, on your phone, a tablet or a second laptop while the game stays in front on your game machine:

- **Routes.** Round trips ranked by profit per hour, near you or across the galaxy, from your own copy of the live EDDN market data.
- **Markets.** The best deal between any two markets you’ve visited, priced for your ship.
- **Haul history.** Profit per hour by route, commodity and ship. Track only counts the trips you fly by hand, with no keys sent to the game.
- **Hub.** Play on more than one machine? One tab, one database, one haul history for all of them.
- **Missions.** Wayfinder plans the order and route for the missions you’ve accepted, and Standings shows your reputation, ranks and permits.
- **Voice callouts.** Piper or your system voice, on the game machine, the hub or a phone.
- **Steam Deck.** It runs under Proton in Desktop and Game Mode, with no sudo and nothing that a SteamOS update wipes.

There’s also an optional **assisted haul loop**: you fly the jumps, and at each station it does the station work for you. Please read the warning in the README before you use it. Frontier counts more than one in-game action per button press as automation, so the assisted loops break the game’s Terms of Use. Don’t run them on an account you’d mind losing. Routes, Markets, haul history and the Hub just read data. Anything else that sends keys to the game is a single action you trigger yourself, so judge those for yourself.

It runs on macOS (through CrossOver), Windows and Linux. Getting started is three commands, and the [README](https://github.com/TheClooneyCollection/EDControlRoom) walks you through setting up your key bindings first. If you get stuck, come and say hi on the [Discord](https://discord.gg/73YSUBhfRG).

## One last thing

I built EDControlRoom for me: to make the trade runs I love a little smoother on a Mac, without taking the flying away. I didn’t plan the seven phases. Each one just followed from the last, because the thing before it was already there.

The best proof of that came after v2.0.0, when a friend wanted something I’d never built, and found that most of it was already waiting for them.

So that’s what “fewer menus” escalated into. Looking back, no single feature carried it. A few decisions did: go fast, but own the shape. Stop and lay a foundation when the code can’t give you what you want. Keep the data in one place. Retire what’s been replaced.

If any of that sounds like your kind of thing:

- **Try it.** The [README](https://github.com/TheClooneyCollection/EDControlRoom) gets you going in three commands.
- **Say hi** on the [Discord](https://discord.gg/73YSUBhfRG).
- **Build on it**, like my friend did. It’s MIT licensed, and the pieces are already there.
- **Work with me.** If you’d like to build something together, [get in touch](/about/).

o7
