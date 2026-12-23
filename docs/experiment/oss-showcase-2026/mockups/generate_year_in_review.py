import json, os, sys, yaml

OUT = sys.argv[1]
THEMES = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

IMG = {
    "tmux": "/_blob/38266ea61a82ee8e310b320b47ae64e7",
    "marina": "/_blob/13d067a8754c0ff867e971fd58b7d254",
    "vision": "/_blob/ad1d5038ba3e403a2b9b997badfbc42c",
    "ed": "/_blob/6d3482b99a27c56b7d8436661e7e71b1",
    "retro": "/_blob/544210557087687e71f8645b5f70fd25",
    "eco": "/_blob/c0c7662fbb149a54b797fd6d9c7f3b1c",
}

GF = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&family=Space+Grotesk:wght@500;700&display=swap">\n'

LIME_GREEN_OLD = dict(id="lime-dark", label="独立配色 · 深色", bg="#0D1309", panel="transparent", ink="#F3F6EA", muted="#B7C2A4",
                 accent="#C6F432", rule="#33432A", surface="#18220F", display="'Space Grotesk', sans-serif",
                 body="Inter, system-ui, sans-serif", mono="'JetBrains Mono', monospace", radius=0,
                 heroColor="#C6F432", heroBg="transparent", heroPad="0", fonts=GF, btnInk="#0D1309", statsNum="#C6F432")
# round 8: Nicholas picked graphite for the dark version
# round 9: on graphite the bright lime stays only on the big "2026"; links and labels use a quieter green,
# the four numbers use the text colour, the way the light version does it
LIME_DARK = dict(LIME_GREEN_OLD, bg="#23262B", surface="#2E3238", rule="#4C525C", muted="#C0C6CF", ink="#F2F4F6", btnInk="#10130B",
                 accent="#A9C379", heroColor="#C6F432")
del LIME_DARK["statsNum"]
LIME_DARK_BLOCK = dict(LIME_DARK, heroBg="#C6F432", heroColor="#10130B", heroPad="10px 20px 14px")
LIME_NAVY = dict(LIME_GREEN_OLD, id="lime-navy", label="深色备选 · 深蓝底", bg="#0A1022", ink="#F1F4FA", muted="#B3BDD6",
                 rule="#2C3760", surface="#141C36", btnInk="#0A1022")
LIME_LIGHT = dict(id="lime-light", label="独立配色 · 浅色", bg="#F4F6EE", panel="transparent", ink="#10130B", muted="#4A5142",
                  accent="#3F6B00", rule="#CFD4C0", surface="#FFFFFF", display="'Space Grotesk', sans-serif",
                  body="Inter, system-ui, sans-serif", mono="'JetBrains Mono', monospace", radius=0,
                  heroColor="#10130B", heroBg="#C6F432", heroPad="10px 20px 14px", fonts=GF, btnInk="#FFFFFF")


def blog_tokens():
    d = yaml.safe_load(open(THEMES))
    res = []
    for t in d:
        if t.get("hidden") or t.get("retired"):
            continue
        tk = t["tokens"]
        variants = []
        for scheme in ("light", "dark"):
            if scheme in tk:
                variants.append((scheme, None, tk[scheme]))
        if t.get("palettes"):
            variants = []
            for p in t["palettes"]:
                merged = dict(tk.get("dark", {})); merged.update(p["tokens"])
                variants.append(("dark", p["label"], merged))
        for scheme, pal, c in variants:
            r = str(tk.get("radius", "0px")).replace("px", "")
            panel = c.get("paper") if t["id"] == "zine" else "transparent"
            name = t["label"] + (" · " + pal if pal else "")
            res.append(dict(id=t["id"] + "-" + scheme + ("-" + pal.lower() if pal else ""), theme=t["id"], scheme=scheme,
                            label=name + (" · 浅色" if scheme == "light" else " · 深色"), bg=c["bg"], panel=panel,
                            ink=c["ink"], muted=c["muted"], accent=c["accent"], rule=c["rule"], surface=c["surface"],
                            display=tk["font"]["display"].replace('"', "'"), body=tk["font"]["body"].replace('"', "'"),
                            mono=tk["font"]["mono"].replace('"', "'"), radius=int(float(r)), heroColor=c["accent"],
                            heroBg="transparent", heroPad="0", fonts="", btnInk=c["bg"] if t["id"] != "zine" else c.get("paper")))
    return res


def fill(tpl, t, **extra):
    v = dict(texture="none", imgShadow="none", cardShadow="none", statsBg="transparent", statsPad="0", bandBg="transparent", bandPad="0",
             labBg="transparent", labPad="0", factPad="0")
    v.update(t); v.update(extra)
    v.setdefault("statsNum", v["ink"]); v.setdefault("labInk", v["accent"])
    v["r"] = str(min(v["radius"], 28)); v["imgR"] = str(max(8, min(v["radius"], 16)))
    v["btnR"] = str(min(v["radius"], 22))
    for k, val in list(v.items()) + [("img_" + k, u) for k, u in IMG.items()]:
        tpl = tpl.replace("@@" + k + "@@", str(val))
    assert "@@" not in tpl, tpl[tpl.index("@@"):tpl.index("@@") + 40]
    assert "{{" not in tpl
    return tpl


HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>@@title@@</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
@@fonts@@<style>
body{margin:0}
a{color:@@accent@@}a:hover{color:@@ink@@}
</style>
</helmet>
"""
TAIL = """</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@@w@@,"height":@@h@@}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
"""

LAB = "font-family: @@mono@@; font-size: 13px; letter-spacing: 0.08em"
H2 = "margin: 0; font-family: @@display@@; font-weight: 700; font-size: 56px; line-height: 1; letter-spacing: -0.02em"
LINK = "display: inline-flex; align-items: center; min-height: 44px; color: @@accent@@"
IMGS = "border: 1px solid @@rule@@; border-radius: @@imgR@@px; box-shadow: @@imgShadow@@"
LABC = LAB + "; color: @@labInk@@; background: @@labBg@@; padding: @@labPad@@; align-self: flex-start"
CARD = "border: 1px solid @@rule@@; border-radius: @@r@@px; background: @@surface@@; box-shadow: @@cardShadow@@"


def stat(n, label, pad):
    return ('<div style="flex: 1 1 220px; padding: ' + pad + '"><div style="font-family: @@display@@; font-weight: 700; font-size: 88px; line-height: 1; color: @@statsNum@@">' + n +
            '</div><div style="' + LAB + '; color: @@muted@@">' + label + '</div></div>\n')


def month(m, body, last=False):
    return ('<div style="padding: 14px ' + ('0' if last else '10px') + ' 0 0"><div style="font-family: @@mono@@; color: @@muted@@; padding-bottom: 10px">' + m + '</div>' + body + '</div>\n')


def hi(s):
    return '<span style="color: @@accent@@; font-weight: 600">' + s + '</span>'


def small(name, line):
    return ('<div style="flex: 1 1 300px; min-width: 0; ' + CARD + '; padding: 24px; display: flex; flex-direction: column; gap: 8px"><div style="font-family: @@display@@; font-weight: 700; font-size: 24px; overflow-wrap: anywhere">' + name +
            '</div><div style="color: @@muted@@; font-size: 16px">' + line + '</div></div>\n')


def story(href, text):
    return ('<a href="' + href + '" style="font-family: @@display@@; font-weight: 700; font-size: 40px; line-height: 1.15; color: @@ink@@; text-decoration: none; padding: 10px 0">' + text + '</a>\n')


YEAR = HEAD + """<div style="background: @@bg@@; color: @@ink@@; font-family: @@body@@; font-size: 17px; line-height: 1.5; min-height: @@h@@px; box-sizing: border-box; padding: 24px 24px 80px; background-image: @@texture@@; background-size: 40px 40px">
<div style="max-width: 1160px; margin: 0 auto; background: @@panel@@; padding: 0 16px 40px; display: flex; flex-direction: column; gap: 104px">

<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; padding: 8px 0 28px; border-bottom: 1px solid @@rule@@; """ + LAB + """">
<span>NICHOLAS CLOONEY / OPEN SOURCE / 2026</span>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px">
<div style="display: flex; align-items: center; gap: 10px"><span style="color: @@muted@@">COLOURS</span>
<div style="display: flex; border: 1px solid @@ink@@; border-radius: @@btnR@@px; overflow: hidden">@@swA@@@@swB@@</div></div>
<a href="@@backHref@@" style=\"""" + LINK + """">@@backText@@</a>
</div>
</div>

<div style="display: flex; flex-direction: column; gap: 28px; align-items: flex-start">
<div style="font-family: @@display@@; font-weight: 700; font-size: 220px; line-height: 0.85; letter-spacing: -0.04em; color: @@heroColor@@; background: @@heroBg@@; padding: @@heroPad@@">2026</div>
<h1 style="margin: 0; font-family: @@display@@; font-weight: 700; font-size: 64px; line-height: 1.05; letter-spacing: -0.02em">A year of shipping in the open</h1>
<p style="margin: 0; font-size: 21px; color: @@muted@@; max-width: 720px">Agent tooling, a resurrected MMORPG, a starship trading desk and a synth that plays itself. All of it public, most of it written about.</p>
<div style="display: flex; flex-wrap: wrap; align-self: stretch; border-top: 1px solid @@rule@@; border-bottom: 1px solid @@rule@@; background: @@statsBg@@; padding: @@statsPad@@">
""" + stat("15", "NEW PUBLIC REPOS", "28px 24px 28px 0") + stat("57", "TMUX-AGENTS RELEASES", "28px 24px") + stat("41", "BLOG POSTS", "28px 24px") + stat("19", "AGENT SKILLS", "28px 0 28px 24px") + """</div>
</div>

<div style="display: flex; flex-direction: column; gap: 24px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">THE YEAR, MONTH BY MONTH</h2>
<div style="overflow-x: auto">
<div style="display: grid; grid-template-columns: repeat(11, minmax(0, 1fr)); min-width: 1040px; border-top: 2px solid @@accent@@; font-size: 13px; line-height: 1.35; overflow-wrap: anywhere">
""" + month("FEB", "Project Etho<br>Private Ingress Engine") + month("MAR", "ProjectDawn") + month("APR", "ProjectSpire") + month("MAY", hi("EDControlRoom") + "<br>ghostty-theme-picker") + month("JUN", "") + month("JUL", "itslam-web") + month("AUG", "") + month("SEP", hi("Project Stone Age")) + month("OCT", hi("tmux-agents")) + month("NOV", "skills<br>Subspace Builder v2") + month("DEC", "project-fm1<br>EcoFlow BLE Board", True) + """</div>
</div>
</div>

<div style="display: flex; flex-wrap: wrap; gap: 48px; align-items: center">
<img src="@@img_tmux@@" alt="tmux-agents: main agent chat driving four missions beside the mission board" style="flex: 3 1 560px; min-width: 0; width: 560px; aspect-ratio: 1400 / 914; object-fit: cover; """ + IMGS + """">
<div style="flex: 2 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 18px">
<div style=\"""" + LABC + """">01 / OCTOBER</div>
<h2 style=\"""" + H2 + """">tmux-agents</h2>
<p style="margin: 0; color: @@muted@@">One conversation with a main agent. A team of Claude and Codex helpers on missions behind it. A board that shows who is working and who needs you.</p>
<div style="font-family: @@display@@; font-weight: 700; font-size: 28px">v1.0.0 to v2.11.0 in 81 days</div>
<div style="display: flex; flex-direction: column; gap: 4px; font-size: 16px">
<a href="ProjectDetail-@@id@@.dc.html" style=\"""" + LINK + """">Open the case study</a>
<a href="https://blog.clooney.io/posts/meet-tmux-agents/" style=\"""" + LINK + """">Read: Meet tmux-agents</a>
<a href="https://github.com/TheClooneyCollection/tmux-agents" style=\"""" + LINK + """">Get it on GitHub</a>
</div>
</div>
</div>

<div style="display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 24px">
<div style="display: flex; flex-direction: column; gap: 18px; flex: 1 1 520px; min-width: 0">
<div style=\"""" + LABC + """">02 / SEPTEMBER</div>
<h2 style=\"""" + H2 + """">Project Stone Age</h2>
<p style="margin: 0; color: @@muted@@; max-width: 620px">石器时代, a classic MMORPG, restored in Godot 4.6 with its original maps, sprites and music. The same world on four kinds of screen.</p>
</div>
<div style=\"""" + LAB + """; line-height: 2">MAC / BROWSER / PHONE / VISION PRO</div>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 24px">
<img src="@@img_vision@@" alt="Project Stone Age floating in an Apple Vision Pro environment above the clouds" style="flex: 1 1 420px; min-width: 0; width: 420px; aspect-ratio: 16 / 9; object-fit: cover; """ + IMGS + """">
<img src="@@img_marina@@" alt="Project Stone Age: the beach at Marina village" style="flex: 1 1 420px; min-width: 0; width: 420px; aspect-ratio: 16 / 9; object-fit: cover; """ + IMGS + """">
</div>
<a href="https://github.com/NicholasClooney/project-stone-age" style=\"""" + LINK + """; font-size: 16px; align-self: flex-start">Get it on GitHub</a>
</div>

<div style="display: flex; flex-wrap: wrap-reverse; gap: 48px; align-items: center">
<div style="flex: 2 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 18px">
<div style=\"""" + LABC + """">03 / MAY</div>
<h2 style=\"""" + H2 + """">EDControl&shy;Room</h2>
<p style="margin: 0; color: @@muted@@">A trading desk for Elite Dangerous. Live prices for 10,000+ markets on your own machine, round trips ranked by profit per hour, and voice callouts.</p>
<div style="display: flex; flex-direction: column; gap: 4px; font-size: 16px">
<a href="https://blog.clooney.io/posts/vision-pro-mvd-alvr-stutter-awdl-channel-hopping/" style=\"""" + LINK + """">Read: playing it in Vision Pro</a>
<a href="https://github.com/TheClooneyCollection/EDControlRoom" style=\"""" + LINK + """">Get it on GitHub</a>
</div>
</div>
<img src="@@img_ed@@" alt="EDControlRoom routes page" style="flex: 3 1 560px; min-width: 0; width: 560px; aspect-ratio: 1160 / 721; object-fit: cover; """ + IMGS + """">
</div>

<div style="display: flex; flex-direction: column; gap: 24px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">ALSO SHIPPED</h2>
<div style="display: flex; flex-wrap: wrap; gap: 24px">
<div style="flex: 1 1 420px; min-width: 0; """ + CARD + """; overflow: hidden; display: flex; flex-direction: column">
<img src="@@img_retro@@" alt="Subspace Builder retro sci-fi theme" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; object-position: top">
<div style="padding: 24px; display: flex; flex-direction: column; gap: 8px"><div style="font-family: @@display@@; font-weight: 700; font-size: 26px">Subspace Builder v2</div><div style="color: @@muted@@; font-size: 16px">Eleven themes, explored in one afternoon. <a href="https://blog.clooney.io/posts/the-blog-themes-i-would-never-have-built/">Read the story</a></div></div>
</div>
<div style="flex: 1 1 420px; min-width: 0; """ + CARD + """; overflow: hidden; display: flex; flex-direction: column">
<img src="@@img_eco@@" alt="EcoFlow BLE Board in a terminal" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; object-position: top left">
<div style="padding: 24px; display: flex; flex-direction: column; gap: 8px"><div style="font-family: @@display@@; font-weight: 700; font-size: 26px">EcoFlow BLE Board</div><div style="color: @@muted@@; font-size: 16px">A power bank turned into a live dashboard. <a href="https://blog.clooney.io/posts/when-a-power-bank-becomes-a-software-product/">Read the story</a></div></div>
</div>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 24px">
""" + small("skills", "19 agent workflows, each one a correction I got tired of repeating.") + small("project-fm1", "Generative game music on a pocket FM synth, plus custom firmware.") + small("itslam-web", "A party card game you can play in the browser right now.") + small("ghostty-theme-picker", "Terminal themes, previewed live as you move.") + small("ProjectSpire", "Slay the Spire 2, taken apart into mods, parsers and data.") + small("ProjectDawn", "A habit log you fill by dragging pills onto a timeline.") + """</div>
</div>

<div style="display: flex; flex-direction: column; gap: 8px; border-top: 2px solid @@accent@@; padding-top: 32px; background: @@bandBg@@; padding: @@bandPad@@; padding-top: 32px">
<h2 style="margin: 0 0 16px; font-weight: 500; """ + LAB + """; color: @@accent@@">READ THE STORIES</h2>
""" + story("https://blog.clooney.io/posts/move-fast-and-not-break-things-with-ai/", "How to move fast and not break things with AI") + story("https://blog.clooney.io/posts/the-blog-themes-i-would-never-have-built/", "The blog themes I would never have built") + story("https://blog.clooney.io/posts/when-a-power-bank-becomes-a-software-product/", "When a power bank becomes a software product") + """<a href="https://blog.clooney.io/" style=\"""" + LINK + """; font-size: 17px; padding-top: 16px; align-self: flex-start">All 41 posts from 2026</a>
</div>

</div>
</div>
""" + TAIL


def fact(k, v):
    return '<div><div style="' + LAB + '; color: @@muted@@">' + k + '</div><div style="font-weight: 600; font-size: 18px">' + v + '</div></div>\n'


def mile(date, ver, text):
    return ('<div style="flex: 1 1 260px; min-width: 0; border-top: 2px solid @@accent@@; padding-top: 14px; display: flex; flex-direction: column; gap: 6px"><div style="' + LAB + '; color: @@muted@@">' + date +
            '</div><div style="font-family: @@display@@; font-weight: 700; font-size: 32px; line-height: 1">' + ver + '</div><div style="color: @@muted@@">' + text + '</div></div>\n')


def post(n, href, text):
    return ('<a href="' + href + '" style="display: flex; gap: 16px; align-items: baseline; min-height: 44px; padding: 10px 0; border-top: 1px solid @@rule@@; color: @@ink@@; text-decoration: none"><span style="' + LAB + '; color: @@accent@@">' + n +
            '</span><span style="font-family: @@display@@; font-weight: 700; font-size: 22px; line-height: 1.2">' + text + '</span></a>\n')


DETAIL = HEAD + """<div style="background: @@bg@@; color: @@ink@@; font-family: @@body@@; font-size: 17px; line-height: 1.5; min-height: @@h@@px; box-sizing: border-box; padding: 24px 24px 80px; background-image: @@texture@@; background-size: 40px 40px">
<div style="max-width: 1160px; margin: 0 auto; background: @@panel@@; padding: 0 16px 40px; display: flex; flex-direction: column; gap: 72px">

<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; padding: 8px 0 28px; border-bottom: 1px solid @@rule@@; """ + LAB + """">
<span>NICHOLAS CLOONEY / PROJECTS / TMUX-AGENTS</span>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px">
<div style="display: flex; align-items: center; gap: 10px"><span style="color: @@muted@@">COLOURS</span>
<div style="display: flex; border: 1px solid @@ink@@; border-radius: @@btnR@@px; overflow: hidden">@@swA@@@@swB@@</div></div>
<a href="@@backHref@@" style=\"""" + LINK + """">@@backText@@</a>
</div>
</div>

<div style="display: flex; flex-direction: column; gap: 24px">
<div style=\"""" + LABC + """">01 / AI AGENT TOOLING</div>
<h1 style="margin: 0; font-family: @@display@@; font-weight: 700; font-size: 128px; line-height: 0.9; letter-spacing: -0.03em; overflow-wrap: anywhere">tmux-agents</h1>
<p style="margin: 0; font-size: 24px; color: @@muted@@; max-width: 820px">Run teams of coding agents on missions, with every conversation within reach without getting overwhelmed.</p>
<div style="display: flex; flex-wrap: wrap; gap: 16px 48px; padding: 24px @@factPad@@; border-top: 1px solid @@rule@@; border-bottom: 1px solid @@rule@@; background: @@statsBg@@">
""" + fact("STARTED", "October 1, 2026") + fact("LATEST", "v2.11.0, December 21") + fact("BUILT WITH", "Bash, tmux, fzf") + fact("WORKS WITH", "Claude Code, Codex") + fact("LICENCE", "MIT") + """</div>
<div style="display: flex; flex-wrap: wrap; gap: 12px">
<a href="https://github.com/TheClooneyCollection/tmux-agents" style="display: inline-flex; align-items: center; min-height: 48px; padding: 0 22px; background: @@accent@@; color: @@btnInk@@; border-radius: @@btnR@@px; font-weight: 600; font-size: 16px; text-decoration: none">View on GitHub</a>
<a href="https://blog.clooney.io/timeline/tmux-agents/" style="display: inline-flex; align-items: center; min-height: 48px; padding: 0 22px; border: 1px solid @@ink@@; color: @@ink@@; border-radius: @@btnR@@px; font-weight: 600; font-size: 16px; text-decoration: none">All 57 releases</a>
</div>
</div>

<img src="@@img_tmux@@" alt="Main chat on the left driving four missions, mission board at the top right, shell at the bottom right" style="width: 100%; aspect-ratio: 1400 / 914; object-fit: cover; """ + IMGS + """">

<div style="display: flex; flex-wrap: wrap; gap: 64px; align-items: flex-start">
<div style="flex: 1 1 420px; min-width: 0; display: flex; flex-direction: column; gap: 18px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">WHY I BUILT IT</h2>
<p style="margin: 0; font-family: @@display@@; font-weight: 700; font-size: 32px; line-height: 1.2">Sub agents used to disappear when their task ended. I wanted each one to stay within reach.</p>
<p style="margin: 0; color: @@muted@@">Each agent runs in a real tmux pane, so I can preview it, step in to give direction, and resume the conversation later.</p>
</div>
<div style="flex: 1 1 420px; min-width: 0; display: flex; flex-direction: column; gap: 18px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">WHAT IT DOES</h2>
<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 10px">
<li>One main conversation leads; helpers work on missions behind it.</li>
<li>A live board shows who is working and who needs you.</li>
<li>Each role gets its own agent and model, so easy work runs on cheap models.</li>
<li>Everything is local: scripts on top of tmux, state in plain files.</li>
</ul>
</div>
</div>

<div style="display: flex; flex-direction: column; gap: 28px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">HOW IT GREW</h2>
<div style="display: flex; flex-wrap: wrap; gap: 24px">
""" + mile("OCTOBER 1", "v1.0.0", "Sub agents in their own panes, messages between them, a status chip. Extracted from my dotfiles with full history.") + mile("NOVEMBER 28", "v2.0.0", "Mission teams: one main agent leads helpers chosen by role, tracked on a live board.") + mile("DECEMBER 21", "v2.11.0", "Chain start and global hooks. 57 releases so far.") + """</div>
</div>

<div style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0 0 12px; font-weight: 500; """ + LAB + """; color: @@accent@@">READ THE STORY</h2>
""" + post("01", "https://blog.clooney.io/posts/meet-tmux-agents/", "Meet tmux-agents") + post("02", "https://blog.clooney.io/posts/the-agent-that-only-talks-to-me/", "You just need one more agent") + post("03", "https://blog.clooney.io/posts/i-gave-my-coding-agents-a-shared-worktree-pool/", "A shared worktree pool") + post("04", "https://blog.clooney.io/posts/move-fast-and-not-break-things-with-ai/", "How to move fast and not break things with AI") + post("05", "https://blog.clooney.io/posts/start-the-chain/", "Start the Chain") + """<div style="padding: 14px 0; border-top: 1px solid @@rule@@; color: @@muted@@">[POST TO WRITE: what changed in v2]</div>
</div>

<div style="display: flex; flex-direction: column; gap: 24px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">GOES WELL WITH</h2>
<div style="display: flex; flex-wrap: wrap; gap: 24px">
<a href="https://github.com/TheClooneyCollection/skills" style="flex: 1 1 300px; min-width: 0; """ + CARD + """; padding: 24px; color: @@ink@@; text-decoration: none; display: flex; flex-direction: column; gap: 8px"><span style="font-family: @@display@@; font-weight: 700; font-size: 24px">skills</span><span style="color: @@muted@@; font-size: 16px">19 workflows for Claude Code and Codex, including the afk and agent-pool skills written for tmux-agents.</span></a>
<a href="https://github.com/TheClooneyCollection/dotfiles" style="flex: 1 1 300px; min-width: 0; """ + CARD + """; padding: 24px; color: @@ink@@; text-decoration: none; display: flex; flex-direction: column; gap: 8px"><span style="font-family: @@display@@; font-weight: 700; font-size: 24px">dotfiles</span><span style="color: @@muted@@; font-size: 16px">The tmux, Ghostty and Emacs setup this tool grew out of.</span></a>
</div>
</div>

<div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; padding-top: 24px; border-top: 2px solid @@accent@@; """ + LAB + """">
<a href="YearInReview@@yearSuffix@@.dc.html" style=\"""" + LINK + """">ALL OF 2026</a>
<span style="display: inline-flex; align-items: center; min-height: 44px">NEXT: 02 / PROJECT STONE AGE</span>
</div>

</div>
</div>
""" + TAIL


def mini(t):
    s = ('<div style="display: flex; flex-direction: column; gap: 10px; width: 640px">'
         '<div style="font: 600 15px system-ui, sans-serif; color: #333333">@@label@@</div>'
         '<div style="background: @@bg@@; padding: 14px; height: 430px; box-sizing: border-box; overflow: hidden">'
         '<div style="background: @@panel@@; color: @@ink@@; font-family: @@body@@; height: 100%; box-sizing: border-box; padding: 18px 22px; display: flex; flex-direction: column; gap: 12px">'
         '<div style="font-family: @@mono@@; font-size: 11px; letter-spacing: 0.08em; border-bottom: 1px solid @@rule@@; padding-bottom: 10px">NICHOLAS CLOONEY / OPEN SOURCE / 2026</div>'
         '<div style="font-family: @@display@@; font-weight: 700; font-size: 104px; line-height: 0.85; letter-spacing: -0.04em; color: @@heroColor@@; background: @@heroBg@@; padding: @@miniPad@@; align-self: flex-start">2026</div>'
         '<div style="font-family: @@display@@; font-weight: 700; font-size: 28px; line-height: 1.1">A year of shipping in the open</div>'
         '<div style="display: flex; gap: 28px; border-top: 1px solid @@rule@@; border-bottom: 1px solid @@rule@@; padding: 10px 0">'
         + "".join('<div><div style="font-family: @@display@@; font-weight: 700; font-size: 34px; line-height: 1">' + n + '</div><div style="font-family: @@mono@@; font-size: 10px; color: @@muted@@">' + l + '</div></div>' for n, l in (("15", "NEW REPOS"), ("57", "RELEASES"), ("41", "POSTS"), ("19", "SKILLS"))) +
         '</div>'
         '<div style="' + CARD + '; padding: 14px 16px; display: flex; justify-content: space-between; align-items: center; gap: 12px"><div><div style="font-family: @@display@@; font-weight: 700; font-size: 20px">tmux-agents</div><div style="color: @@muted@@; font-size: 14px">Teams of coding agents on missions.</div></div><span style="color: @@accent@@; font-weight: 600; font-size: 14px; text-decoration: underline">Case study</span></div>'
         '</div></div></div>\n')
    return fill(s, t, miniPad=('6px 10px 8px' if t['heroBg'] != 'transparent' else '0'))


def blank(label):
    return ('<div style="display: flex; flex-direction: column; gap: 10px; width: 640px"><div style="font: 600 15px system-ui, sans-serif; color: #333333">' + label +
            '</div><div style="height: 430px; box-sizing: border-box; border: 1px dashed #999999; display: flex; align-items: center; justify-content: center; font: 15px system-ui, sans-serif; color: #555555">This theme has no ' + ('light' if '浅色' in label else 'dark') + ' mode</div></div>\n')


def entry_panel(t):
    s = ('<div style="background: @@bg@@; padding: 24px">'
         '<div style="background: @@panel@@; color: @@ink@@; font-family: @@body@@; font-size: 17px; line-height: 1.5; max-width: 1080px; margin: 0 auto; padding: 24px 16px 32px; display: flex; flex-direction: column; gap: 28px">'
         '<div style="font: 600 14px system-ui, sans-serif; color: @@muted@@">@@label@@</div>'
         '<div style="font-family: @@display@@; font-weight: 700; font-size: 56px; line-height: 1">Projects</div>'
         '<a href="YearInReview@@yearSuffix@@.dc.html" style="' + CARD + '; padding: 28px 32px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 24px; color: @@ink@@; text-decoration: none">'
         '<span style="display: flex; flex-wrap: wrap; align-items: center; gap: 28px"><span style="font-family: @@display@@; font-weight: 700; font-size: 96px; line-height: 0.85; letter-spacing: -0.04em; color: @@accent@@">2026</span>'
         '<span style="display: flex; flex-direction: column; gap: 6px"><span style="' + LAB + '; color: @@muted@@">YEAR IN REVIEW</span><span style="font-family: @@display@@; font-weight: 700; font-size: 28px; line-height: 1.1">A year of shipping in the open</span><span style="color: @@muted@@; font-size: 16px">15 new repos, 57 releases of one tool, 41 posts.</span></span></span>'
         '<span style="display: inline-flex; align-items: center; min-height: 48px; padding: 0 22px; background: @@accent@@; color: @@btnInk@@; border-radius: @@btnR@@px; font-weight: 600; font-size: 16px">See the year</span></a>'
         '<div style="border: 1px dashed @@rule@@; border-radius: @@r@@px; padding: 20px 24px; color: @@muted@@; font-size: 15px">Your existing Projects page continues here: filter, Active Projects, Archive.</div>'
         '</div></div>\n')
    return s


def write(name, text):
    open(os.path.join(OUT, name), "w").write(text)
    return len(text)




def prow(name, href, line, tech, posts, year):
    return ('<div style="display: flex; flex-wrap: wrap; gap: 8px 32px; align-items: baseline; padding: 18px 0; border-top: 1px solid @@rule@@">'
            '<div style="flex: 3 1 380px; min-width: 0"><a href="' + href + '" style="font-family: @@display@@; font-weight: 700; font-size: 24px; color: @@ink@@; text-decoration: none">' + name + '</a><div style="color: @@muted@@; font-size: 16px">' + line + '</div></div>'
            '<div style="flex: 2 1 220px; min-width: 0; ' + LAB + '; color: @@muted@@">' + tech + '</div>'
            '<div style="flex: 1 1 120px; min-width: 0; font-size: 15px; color: @@accent@@">' + posts + '</div>'
            '<div style="flex: 0 0 48px; ' + LAB + '; color: @@muted@@; text-align: right">' + year + '</div></div>\n')


def feat(img, basis, alt, chip, name, line, meta, links, panel=None):
    if panel is None:
        top = '<img src="@@img_' + img + '@@" alt="' + alt + '" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; object-position: top left">'
    else:
        top = ('<div style="width: 100%; aspect-ratio: 16 / 10; box-sizing: border-box; background: @@bg@@; border-bottom: 1px solid @@rule@@; padding: 22px 24px; display: flex; flex-direction: column; justify-content: space-between; overflow: hidden">' + panel + '</div>')
    return ('<div style="flex: 1 1 ' + basis + 'px; min-width: 0; ' + CARD + '; overflow: hidden; display: flex; flex-direction: column">' + top +
            '<div style="padding: 24px; display: flex; flex-direction: column; gap: 10px; flex-grow: 1"><div style="' + LABC + '">' + chip + '</div>'
            '<div style="font-family: @@display@@; font-weight: 700; font-size: 32px; line-height: 1.05; overflow-wrap: anywhere">' + name + '</div>'
            '<div style="color: @@muted@@; flex-grow: 1">' + line + '</div><div style="' + LAB + '; color: @@muted@@">' + meta + '</div>'
            '<div style="display: flex; flex-wrap: wrap; gap: 4px 20px; font-size: 16px">' + links + '</div></div></div>\n')


SKILLS_PANEL = ('<div style="font-family: @@display@@; font-weight: 700; font-size: 84px; line-height: 0.9; color: @@accent@@">19</div>'
                '<div style="font-family: @@mono@@; font-size: 13px; line-height: 1.7; color: @@muted@@">afk · catch-up · wrap-up · release · design-lab · docs-preview · tiny-slice · vet-app-install · agent-pool</div>')


def lk(href, text):
    return '<a href="' + href + '" style="' + LINK + '">' + text + '</a>'


def chipbtn(text, on=False):
    return ('<button type="button" style="min-height: 44px; padding: 0 18px; border: 1px solid @@ink@@; border-radius: @@btnR@@px; background: ' + ('@@ink@@' if on else 'transparent') + '; color: ' + ('@@bg@@' if on else '@@ink@@') + '; font: 600 15px @@body@@">' + text + '</button>')


B = "https://blog.clooney.io"
G = "https://github.com/"
PROJECTS = HEAD + """<div style="background: @@bg@@; color: @@ink@@; font-family: @@body@@; font-size: 17px; line-height: 1.5; min-height: @@h@@px; box-sizing: border-box; padding: 24px 24px 80px; background-image: @@texture@@; background-size: 40px 40px">
<div style="max-width: 1160px; margin: 0 auto; background: @@panel@@; padding: 0 16px 40px; display: flex; flex-direction: column; gap: 72px">

<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; padding: 8px 0 28px; border-bottom: 1px solid @@rule@@; """ + LAB + """">
<span>NICHOLAS CLOONEY / PROJECTS</span>
<div style="display: flex; flex-wrap: wrap; gap: 24px">""" + lk(B + "/", "BLOG") + lk(B + "/timeline/", "TIMELINE") + lk(B + "/about/", "ABOUT") + """</div>
</div>

<div style="display: flex; flex-direction: column; gap: 24px">
<h1 style="margin: 0; font-family: @@display@@; font-weight: 700; font-size: 128px; line-height: 0.9; letter-spacing: -0.03em">Projects</h1>
<p style="margin: 0; font-size: 24px; color: @@muted@@; max-width: 820px">Things I build in the open: tooling for coding agents, games brought back to life, and small tools I needed myself.</p>
</div>

<a href="YearInReview@@yearSuffix@@.dc.html" style=\"""" + CARD + """; padding: 28px 32px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 24px; color: @@ink@@; text-decoration: none">
<span style="display: flex; flex-wrap: wrap; align-items: center; gap: 28px"><span style="font-family: @@display@@; font-weight: 700; font-size: 96px; line-height: 0.85; letter-spacing: -0.04em; color: @@heroColor@@; background: @@heroBg@@; padding: @@miniPad@@">2026</span>
<span style="display: flex; flex-direction: column; gap: 6px"><span style=\"""" + LAB + """; color: @@muted@@">YEAR IN REVIEW</span><span style="font-family: @@display@@; font-weight: 700; font-size: 28px; line-height: 1.1">A year of shipping in the open</span><span style="color: @@muted@@; font-size: 16px">15 new repos, 57 releases of one tool, 41 posts.</span></span></span>
<span style="display: inline-flex; align-items: center; min-height: 48px; padding: 0 22px; background: @@accent@@; color: @@btnInk@@; border-radius: @@btnR@@px; font-weight: 600; font-size: 16px">See the year</span>
</a>

<div style="display: flex; flex-direction: column; gap: 28px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">FEATURED</h2>
<div style="display: flex; flex-wrap: wrap; gap: 28px">
""" + feat("tmux", "480", "tmux-agents main chat and mission board", "AI AGENTS", "tmux-agents", "Run teams of coding agents on missions, with every conversation within reach.", "BASH · TMUX · 57 RELEASES", lk("ProjectDetail-@@detailId@@.dc.html", "Case study") + lk(B + "/posts/meet-tmux-agents/", "6 posts") + lk(G + "TheClooneyCollection/tmux-agents", "GitHub")) + feat("marina", "480", "Project Stone Age at Marina village", "GAMES", "Project Stone Age", "A classic MMORPG restored in Godot, on Mac, browser, phone and Vision Pro.", "GODOT 4.6 · GDSCRIPT · VISIONOS", lk(G + "NicholasClooney/project-stone-age", "GitHub")) + feat("ed", "320", "EDControlRoom routes page", "GAMES", "EDControlRoom", "A control room for Elite Dangerous traders, on any device on your LAN.", "PYTHON · EDDN · PIPER TTS", lk(B + "/posts/vision-pro-mvd-alvr-stutter-awdl-channel-hopping/", "1 post") + lk(G + "TheClooneyCollection/EDControlRoom", "GitHub")) + feat("retro", "320", "11ty Subspace Builder in its retro sci-fi theme", "WEB", "11ty Subspace Builder", "The blog starter behind this site: eleven themes and share cards built for you.", "ELEVENTY · NUNJUCKS · V2.0.0", lk(B + "/posts/subspace-builder-v2/", "5 posts") + lk("https://subspace-builder.nicholas.clooney.io/", "Live demo") + lk(G + "TheClooneyCollection/11ty-subspace-builder", "GitHub")) + feat("", "320", "", "AI AGENTS", "skills", "Workflows for Claude Code and Codex, each one a correction I got tired of repeating.", "AGENT SKILLS · MARKDOWN", lk(B + "/posts/building-ai-agent-workflows-that-accumulate-context/", "2 posts") + lk(G + "TheClooneyCollection/skills", "GitHub"), panel=SKILLS_PANEL) + """</div>
</div>

<div style="display: flex; flex-direction: column; gap: 24px">
<h2 style="margin: 0; font-weight: 500; """ + LAB + """; color: @@accent@@">ALL PROJECTS</h2>
<div style="display: flex; flex-wrap: wrap; gap: 8px">""" + chipbtn("All", True) + chipbtn("AI agents") + chipbtn("Games") + chipbtn("Web") + chipbtn("Terminal") + chipbtn("Hardware") + chipbtn("Infra") + """</div>
<div style="display: flex; flex-direction: column; border-bottom: 1px solid @@rule@@">
""" + prow("project-fm1", G + "NicholasClooney/project-fm1", "Generative game music and firmware for a pocket FM synth.", "RUST · PYTHON · BLE MIDI", "", "2026") + prow("EcoFlow BLE Board", G + "NicholasClooney/project-ecoflow", "A power bank's ports, live on your Mac.", "PYTHON · BLUETOOTH LE", "2 posts", "2026") + prow("itslam-web", "https://itslam.clooney.io", "An unofficial web edition of a party card game.", "TYPESCRIPT · WEBSOCKET", "", "2026") + prow("ghostty-theme-picker", G + "NicholasClooney/ghostty-theme-picker", "Preview Ghostty themes live in the terminal.", "PYTHON · TUI", "1 post", "2026") + prow("ProjectSpire", G + "NicholasClooney/ProjectSpire", "Slay the Spire 2 internals as mods, parsers and data.", "C# · GODOT · PYTHON", "1 post", "2026") + prow("ProjectDawn", G + "NicholasClooney/ProjectDawn", "A drag-to-log habit timeline for iPhone and Mac.", "SWIFT · SWIFTUI", "1 post", "2026") + prow("Project Etho", "https://etho.clooney.io/", "A creator's appearances across the web as a timeline.", "PYTHON · ELEVENTY", "", "2026") + prow("Private Ingress Engine", G + "TheClooneyCollection/private-ingress-engine-template", "Services on your own domains, reachable only on your tailnet.", "DOCKER · TAILSCALE · CADDY", "1 post", "2026") + prow("dotfiles", G + "TheClooneyCollection/dotfiles", "My macOS setup: fish, tmux, Ghostty and Emacs.", "EMACS · TMUX · SHELL", "3 posts", "2015") + """</div>
<a href=\"""" + B + """/projects/" style=\"""" + LINK + """; align-self: flex-start">Archive: 6 earlier projects</a>
</div>

</div>
</div>
""" + TAIL


def seg(t, text, href=None):
    base = "display: inline-flex; align-items: center; min-height: 44px; padding: 0 14px; "
    if href is None:
        return '<span style="' + base + 'background: ' + t["ink"] + '; color: ' + t["bg"] + '">' + text + '</span>'
    return '<a href="' + href + '" style="' + base + 'color: ' + t["ink"] + '; text-decoration: none">' + text + '</a>'


blog = blog_tokens()
by = {b["id"]: b for b in blog}
glassL, glassD = dict(by["glass-light"]), dict(by["glass-dark"])
# (tokens, year suffix, twin tokens id, twin year suffix, mode)
sets = [(LIME_DARK, "", "glass-dark", "-glass-dark", "dark", "B 年度回顾 · 新主题深色（石墨，亮绿只留在 2026）"),
        (LIME_LIGHT, "-lime-light", "glass-light", "-glass-light", "light", "B 年度回顾 · 新主题浅色"),
        (glassL, "-glass-light", "lime-light", "-lime-light", "light", "B 年度回顾 · 切回读者主题 Soft Glass 浅色"),
        (glassD, "-glass-dark", "lime-dark", "", "dark", "B 年度回顾 · 切回读者主题 Soft Glass 深色")]
boards = {}
YH, DH, PH = 5020, 3260, 3120
pos = {"lime-dark": 0, "lime-light": 1360, "glass-light": 2720, "glass-dark": 4080}
for t, suf, twin, twinsuf, mode, title in sets:
    is_lime = t["id"].startswith("lime")
    x = pos[t["id"]]
    fn = "YearInReview" + suf + ".dc.html"
    swA = seg(t, "2026 EDITION", None if is_lime else "YearInReview" + twinsuf + ".dc.html")
    swB = seg(t, "YOUR THEME: SOFT GLASS", "YearInReview" + twinsuf + ".dc.html" if is_lime else None)
    write(fn, fill(YEAR, t, title="2026 year in review, " + t["id"], w=1280, h=YH, swA=swA, swB=swB,
                   backHref="Projects-glass-" + mode + ".dc.html", backText="BACK TO PROJECTS"))
    boards[fn] = {"x": x, "y": 0, "w": 1280, "h": YH, "title": title, "expand": "fill", "page": "review", "is_interactive": True}
    dn = "ProjectDetail-" + t["id"] + ".dc.html"
    swA = seg(t, "2026 EDITION", None if is_lime else "ProjectDetail-" + twin + ".dc.html")
    swB = seg(t, "YOUR THEME: SOFT GLASS", "ProjectDetail-" + twin + ".dc.html" if is_lime else None)
    write(dn, fill(DETAIL, t, title="tmux-agents case study, " + t["id"], w=1280, h=DH, yearSuffix=suf, swA=swA, swB=swB,
                   backHref="YearInReview" + suf + ".dc.html", backText="BACK TO 2026"))
    boards[dn] = {"x": x, "y": 5760, "w": 1280, "h": DH, "title": "项目详情页 · " + ("新主题" if is_lime else "Soft Glass") + (" 深色" if mode == "dark" else " 浅色"), "expand": "fill", "page": "review", "is_interactive": True}
    pn = "Projects-" + t["id"] + ".dc.html"
    # the year page always opens in its own colours: link to the lime variant of the same mode
    ysuf = "" if mode == "dark" else "-lime-light"
    write(pn, fill(PROJECTS, t, title="Projects page, " + t["id"], w=1280, h=PH, yearSuffix=ysuf, detailId=("lime-" + mode),
                   miniPad=("8px 14px 10px" if t["heroBg"] != "transparent" else "0")))
    boards[pn] = {"x": {"glass-light": 0, "glass-dark": 1360, "lime-light": 2720, "lime-dark": 4080}[t["id"]], "y": 0, "w": 1280, "h": PH,
                  "title": "Projects 页 · " + ("新主题" if is_lime else "博客默认主题 Soft Glass") + (" 深色" if mode == "dark" else " 浅色"), "expand": "fill", "page": "projects", "is_interactive": True}

t = LIME_NAVY
write("YearInReview-alt-navy.dc.html", fill(YEAR, dict(t, id="lime-dark"), title="2026 year in review, navy alternative", w=1280, h=YH,
      swA=seg(t, "2026 EDITION"), swB=seg(t, "YOUR THEME: SOFT GLASS", "YearInReview-glass-dark.dc.html"),
      backHref="Projects-glass-dark.dc.html", backText="BACK TO PROJECTS"))
boards["YearInReview-alt-navy.dc.html"] = {"x": -1360, "y": 0, "w": 1280, "h": YH, "title": "深色备选：深蓝底配荧光绿（只换了颜色）", "expand": "fill", "page": "review", "is_interactive": True}

# dark colour tries (round 6): same layout, lighter backgrounds
def _lum(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def _cr(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


TRIES = [
    ("moss", "1 苔绿：比墨绿亮一档", dict(bg="#1B2814", surface="#25351C", rule="#44583A", muted="#BFCBAE", ink="#F3F6EA")),
    ("olive", "2 橄榄：更亮，偏暖的绿灰", dict(bg="#2B3421", surface="#36412A", rule="#58674B", muted="#C9D2B9", ink="#F5F7EE")),
    ("graphite", "3 石墨：中性深灰，不带绿", dict(bg="#23262B", surface="#2E3238", rule="#4C525C", muted="#C0C6CF", ink="#F2F4F6")),
    ("charcoal", "4 暖炭：偏暖的深灰", dict(bg="#2A2723", surface="#36322D", rule="#5A5449", muted="#CEC7BA", ink="#F6F3EC")),
    ("slate", "5 板岩蓝：比深蓝亮，灰一些", dict(bg="#1F2840", surface="#2A3453", rule="#46537B", muted="#BCC6DE", ink="#F1F4FA")),
    ("teal", "6 深青：蓝绿之间", dict(bg="#133331", surface="#1C423F", rule="#3B635E", muted="#B5D0CC", ink="#EEF6F4")),
]
tryrows, cells = [], [mini(dict(LIME_GREEN_OLD, label="之前的：墨绿底（你说太深）"))]
for i, (slug, label, c) in enumerate(TRIES):
    t = dict(LIME_GREEN_OLD, **c); t["btnInk"] = "#10130B"; t["label"] = label
    for fg in ("muted", "ink", "accent"):
        for bgk in ("bg", "surface"):
            assert _cr(t[fg], t[bgk]) >= 4.5, (slug, fg, bgk, _cr(t[fg], t[bgk]))
    print("try", slug, "bg lum %.3f" % _lum(t["bg"]), "muted/surface %.1f" % _cr(t["muted"], t["surface"]), "accent/bg %.1f" % _cr(t["accent"], t["bg"]))
    fn = "YearInReview-try-" + slug + ".dc.html"
    write(fn, fill(YEAR, dict(t, id="lime-dark"), title="2026 year in review, dark try " + slug, w=1280, h=YH,
          swA=seg(t, "2026 EDITION"), swB=seg(t, "YOUR THEME: SOFT GLASS", "YearInReview-glass-dark.dc.html"),
          backHref="Projects-glass-dark.dc.html", backText="BACK TO PROJECTS"))
    boards[fn] = {"x": 1480 + i * 1360, "y": 0, "w": 1280, "h": YH, "title": "深色试色 " + label, "expand": "fill", "page": "tries", "is_interactive": True}
    cells.append(mini(t))
cells.append(mini(dict(LIME_LIGHT, label="参考：你喜欢的浅色版")))
for i in range(0, len(cells), 2):
    tryrows.append(cells[i] + cells[i + 1])
TW = 1400
TH = 80 + 150 + len(tryrows) * (430 + 28 + 40) + 40
tsheet = HEAD.replace("@@fonts@@", GF).replace("a{color:@@accent@@}a:hover{color:@@ink@@}", "") + '<div style="width: ' + str(TW) + 'px; height: ' + str(TH) + 'px; box-sizing: border-box; background: #EDEDED; padding: 40px; display: flex; flex-direction: column; gap: 40px; font-family: system-ui, sans-serif">\n<div style="display: flex; flex-direction: column; gap: 8px"><h1 style="margin: 0; font-size: 34px; color: #111111">深色版试色：六套更浅的底色</h1><p style="margin: 0; font-size: 16px; color: #333333; max-width: 900px">同一个首屏，只换底色、卡片、分隔线和次要文字的颜色，荧光绿不变。左上是现在的墨绿底，右下是浅色版，方便对照。每一套的整页在右边。</p></div>\n' + "".join('<div style="display: flex; gap: 40px">\n' + r + '</div>\n' for r in tryrows) + '</div>\n' + TAIL
tsheet = tsheet.replace("@@title@@", "Dark colour tries").replace("@@w@@", str(TW)).replace("@@h@@", str(TH))
assert "@@" not in tsheet and "{{" not in tsheet
write("DarkTries.dc.html", tsheet)
boards["DarkTries.dc.html"] = {"x": 0, "y": 0, "w": TW, "h": TH, "title": "深色版试色总览：首屏并排对比", "page": "tries"}

# finalists (round 7): graphite and warm charcoal as full sets
for col, (slug, label) in enumerate((("graphite", "石墨"), ("charcoal", "暖炭"))):
    c = dict(next(x for x in TRIES if x[0] == slug)[2])
    fid = "fin-" + slug
    t = dict(LIME_GREEN_OLD, **c); t["btnInk"] = "#10130B"; t["id"] = fid
    x0 = col * 4240
    fn = "YearInReview-" + fid + ".dc.html"
    write(fn, fill(YEAR, t, title="2026 year in review, " + slug, w=1280, h=YH,
          swA=seg(t, "2026 EDITION"), swB=seg(t, "YOUR THEME: SOFT GLASS", "YearInReview-glass-dark.dc.html"),
          backHref="Projects-" + fid + ".dc.html", backText="BACK TO PROJECTS"))
    boards[fn] = {"x": x0, "y": 0, "w": 1280, "h": YH, "title": label + " · 年度回顾", "expand": "fill", "page": "finalists", "is_interactive": True}
    dn = "ProjectDetail-" + fid + ".dc.html"
    write(dn, fill(DETAIL, t, title="tmux-agents case study, " + slug, w=1280, h=DH, yearSuffix="-" + fid,
          swA=seg(t, "2026 EDITION"), swB=seg(t, "YOUR THEME: SOFT GLASS", "ProjectDetail-glass-dark.dc.html"),
          backHref="YearInReview-" + fid + ".dc.html", backText="BACK TO 2026"))
    boards[dn] = {"x": x0 + 1360, "y": 0, "w": 1280, "h": DH, "title": label + " · 项目详情页", "expand": "fill", "page": "finalists", "is_interactive": True}
    pn = "Projects-" + fid + ".dc.html"
    write(pn, fill(PROJECTS, t, title="Projects page, " + slug, w=1280, h=PH, yearSuffix="-" + fid, detailId=fid, miniPad="0"))
    boards[pn] = {"x": x0 + 2720, "y": 0, "w": 1280, "h": PH, "title": label + " · Projects 页", "expand": "fill", "page": "finalists", "is_interactive": True}

# round 9 alternative: same quiet colours, "2026" on a lime block exactly like the light version
t = LIME_DARK_BLOCK
write("YearInReview-alt-block.dc.html", fill(YEAR, t, title="2026 year in review, graphite, lime block", w=1280, h=YH,
      swA=seg(t, "2026 EDITION"), swB=seg(t, "YOUR THEME: SOFT GLASS", "YearInReview-glass-dark.dc.html"),
      backHref="Projects-glass-dark.dc.html", backText="BACK TO PROJECTS"))
boards["YearInReview-alt-block.dc.html"] = {"x": -1360, "y": 0, "w": 1280, "h": YH, "title": "备选：2026 放在亮绿色块上，和浅色版一样", "expand": "fill", "page": "review", "is_interactive": True}

# theme sheet
rows = [mini(dict(LIME_LIGHT, label="新主题（年度回顾默认）· 浅色")) + mini(dict(LIME_DARK, label="新主题（年度回顾默认）· 深色"))]
order = ["paper", "swiss", "brutalist", "zine", "glass", "starship", "retro-futurist"]
for th in order:
    rows.append(mini(by[th + "-light"]) + mini(by[th + "-dark"]))
rows.append(mini(by["liquid-glass-light-light"]) + mini(by["liquid-glass-dark-dark-aurora"]))
rows.append(blank("Liquid Glass · Indigo · 浅色") + mini(by["liquid-glass-dark-dark-indigo"]))
rows.append(blank("Halo · 浅色") + mini(by["holo-dark"]))
SW = 1400
SH = 80 + 150 + len(rows) * (430 + 28 + 40) + 40
sheet = HEAD.replace("@@fonts@@", GF).replace("a{color:@@accent@@}a:hover{color:@@ink@@}", "") + '<div style="width: ' + str(SW) + 'px; height: ' + str(SH) + 'px; box-sizing: border-box; background: #EDEDED; padding: 40px; display: flex; flex-direction: column; gap: 40px; font-family: system-ui, sans-serif">\n<div style="display: flex; flex-direction: column; gap: 8px"><h1 style="margin: 0; font-size: 34px; color: #111111">Year in review in every blog theme</h1><p style="margin: 0; font-size: 16px; color: #333333; max-width: 900px">The first screen of the 2026 page, drawn with each theme&#39;s own colours, fonts and corner radius from themes.yaml. The new theme is the first row. Light on the left, dark on the right.</p></div>\n' + "".join('<div style="display: flex; gap: 40px">\n' + r + '</div>\n' for r in rows) + '</div>\n' + TAIL
sheet = sheet.replace("@@title@@", "Year in review in every blog theme").replace("@@w@@", str(SW)).replace("@@h@@", str(SH))
assert "@@" not in sheet and "{{" not in sheet
write("ThemeSheet.dc.html", sheet)
boards["ThemeSheet.dc.html"] = {"x": 5440, "y": 0, "w": SW, "h": SH, "title": "年度回顾首屏 × 新主题和博客全部主题（浅色 / 深色）", "page": "review"}

json.dump({"boards": boards, "sheet": [SW, SH]}, open(os.path.join(OUT, "_boards.json"), "w"), ensure_ascii=False, indent=1)
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)))
