---
title: "Trying Out Claude Duet, Surprisingly Familiar Feeling"
date: 2026-12-24
time: "12:00"
draft: true
tags:
  - ai
  - agents
  - tmux-agents
  - workflow
excerpt: |
  For the last two days I’ve been working in Claude Duet. It felt familiar straight away. It’s the shape I’ve been building towards with tmux-agents, with a level of polish it doesn’t have. Yet. (It’s always one or a few agent sessions away. 😝)
---

For the last two days I’ve been working in Claude Duet. It felt familiar straight away. It’s the shape I’ve been building towards with tmux-agents, with a level of polish it doesn’t have. Yet. (It’s always one or a few agent sessions away. 😝)

So this isn’t a review. It’s what I liked, the one thing I missed, and the question it leaves me with for my own setup.

[[toc]]

## One agent to talk to

In tmux-agents, every project has a main agent, and that’s the only one I talk to. It hands the work to other agents, and I stay in one conversation instead of five.

Each mission goes to an interface: a short-lived agent that coordinates all the sub-agents on that mission, whether that’s a worker, a researcher or a reviewer. The interface is the one doing the coordinating, so its life cycle is limited to the mission and limited numbers of sub agents. That way it doesn’t grow without end when a mission has a lot to do.

Claude Duet works the same way. I talk to one main agent. The longer jobs go off to be done somewhere else, and it comes back when there’s something for me to look at.

I didn’t have to learn anything. It’s how I already work.

## The part I enjoy: I never leave the app

When Claude Duet makes something, a draft, a prototype, a design mockup, it opens right there in the same application. I look at it, I say what’s wrong, and it changes. I don’t switch to a browser. I don’t go looking for a file.

Two examples from these two days.

I’m working on a new page for this blog. One evening I went through round after round of mockups: the dark version is too flat, now it’s too dark, try a few more... Every round opened in the same place, and I gave every piece of feedback in the same place.

I also drafted a long article about EDControlRoom this way. The draft was a document inside the app. I left comments on the paragraphs I wasn’t happy with, and the changes came back as suggestions for me to accept.

And then there’s the voice input, which is really nice. This post started that way: a rambling voice note in the middle of another task.

None of this is a new idea. It’s quality of life. But when you give feedback again and again in one evening, quality of life is the most important aspect of the experience.

## Could I build this myself?

I’ve been thinking about the gap between this and what I could do with the main Claude application and my own tmux-agents.

The idea is the same: one agent I talk to, which just dispatches the work to other agents. I’d been thinking about exactly that for tmux-agents anyway. So yes, I think I could get the shape of it.

But getting it to the same level of polish would take a lot of work. The dispatching I can do. Looking at a mockup and saying “no, lighter” without ever leaving the conversation is the hard part, and it’s the part that has made these two days wonderful.

## One agent to rule them all?

There’s one part I’m not sure I’d copy: a single main agent for everything.

In tmux-agents, each project has its own main agent, and that’s deliberate. I’m careful about context. I clear a session or compact the conversation on purpose, and I set the context window to about 250K, even though the model is capable of 1 million.

Part of that is research-based. An NVIDIA paper, “You don’t need long context”, found that keeping the context short through frequent compaction costs frontier models little to no accuracy, and sometimes even improves it. The other part is simply economical. Long-running sessions run up your bill faster than shorter ones.

Now imagine one universal main agent talking to five or seven projects, each with three or four things working together. That one agent to rule them all would have to pass a lot of information back and forth, and that’s quite a wasteful way for your tokens to go.

So I still prefer what I’m doing now. It feels smarter, and it’s more economical. But I’m not sure whether there’s a better way.

## The one thing I missed: flexibility

There’s one downside, and it’s the other side of the polish.

Sometimes I want just one session to have a particular model as its working agent, like spinning up a Fable agent for a difficult task. In Claude Duet I can’t do that. In tmux-agents I can, because it’s basically running in my terminal. It’s my setup, so if I want one agent to be different from the rest, I can just tell the main agent to do so.

That’s the trade. Here I get the polish, and I give up some control. In my terminal I get all the control, but I need to build the polish myself.

## So far

Two days isn’t long, so this is a first impression.

What I’ve seen is that the idea I’ve been building towards works, and that it’s much nicer when everything opens in one place. The question I’m left with is for tmux-agents: how much of that can I have without giving up the terminal?
