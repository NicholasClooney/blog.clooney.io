---
title: "When a Power Bank Becomes a Software Product"
date: 2026-12-04
time: "00:33"
tags:
  - hardware
  - usb-c
excerpt: |
  I bought an EcoFlow RAPID Pro for its charge limit. Then I found myself debugging the limit, watching its input disappear, and wishing my SHARGE had one more setting.
---

In [my previous post](/posts/a-power-bank-as-a-desk-power-router/), I left a SHARGE HyperTower 170W between the wall charger and my desk devices. The feature I wanted next was simple: let me leave it plugged in without keeping its battery at 100%.

I bought an EcoFlow RAPID Pro 20,000mAh / 230W for £47.50 on Amazon UK. A charge limit, an app, per-port readings and firmware updates sounded like exactly the upgrade I wanted. Then I found myself debugging a power bank.

These are early observations from one unit, starting on 3 December 2026, with firmware 6.1.0.1 after the update described below. The numbers come from the device and its app, not an independent USB power meter. More testing is still to come.

[[toc]]

<style>
.rapid-evidence { margin: 1.5rem 0; }
.rapid-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
.rapid-evidence a { display: block; }
.rapid-evidence img { display: block; width: 100%; max-width: 22rem; height: auto; margin: auto; border-radius: .6rem; }
.rapid-evidence figcaption { text-align: center; font-size: .9em; margin-top: .8rem; }
@media (max-width: 540px) { .rapid-pair { grid-template-columns: 1fr; } }
</style>

## I just wanted an 80% limit

The SHARGE already did much of what I wanted on my desk. What I couldn't find was a setting to stop charging its own battery before it was full.

On the EcoFlow, I enabled battery health management and set the discharge limit to 20% and the charge limit to 80%. The app says charging or discharging will stop when the battery reaches those limits. I haven't tested enforcement of the lower limit yet. The upper limit wouldn't go below 80%, so keeping it at 50–60% on the desk wasn't an option.

The app is appealing. It shows input and output power, voltage and current for each USB-C port, and sometimes battery percentage to two decimal places. I could watch the charger, the bank and the laptop interacting instead of guessing from a charging icon.

## Then the limit stopped working

The 80% limit initially worked. After updating to firmware 6.1.0.1, I saw the battery continue charging beyond it.

At first, the display showed 80.01%, with 31.6W coming in and 30.3W going out. That alone didn't look alarming: the input could have been supplying the connected device, with a small difference for losses and the bank's own electronics.

Then I disconnected the output. The app showed 80.86%, 25.7W input and no output. The reported battery level subsequently passed 81%. Both the app and the physical device still showed the configured 80% limit.

<figure class="rapid-evidence">
<div class="rapid-pair">
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/charge-limits.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/charge-limits.jpg" alt="Battery health management enabled, with a 20% discharge limit and 80% charge limit." width="591" height="1280" loading="lazy"></a>
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/charging-above-limit.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/charging-above-limit.jpg" alt="Battery at 80.86%, with 25.7W input and 0W output." width="591" height="1280" loading="lazy"></a>
</div>
<figcaption>The configured limit, and the later reading above it. With no output connected, the input could no longer be explained simply as power going to my laptop.</figcaption>
</figure>

I discharged it to roughly 79%, reconnected the charger, and let it charge back to 80%. This time, input stopped as expected.

That feels like the sort of problem where crossing a threshold gets a state machine back into the right state. But that is a hypothesis, not a diagnosis. I don't know the implementation, and one recovery doesn't establish either a reliable workaround or a confirmed regression in this firmware version.

## It worked, until it didn't

After that recovery, I observed roughly 56W input and 52W output to the laptop, with the reported battery level staying at 80.01% during that observation period. That was the behaviour I had wanted: power my desk while keeping the bank around its limit.

It didn't stay that simple. With the charger still connected, I later saw the battery fall to 78–79% and charge back to 80%. At times the app reported no input at all while the battery supplied the output.

<figure class="rapid-evidence">
<div class="rapid-pair">
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/input-stopped.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/input-stopped.jpg" alt="23:11: discharging at 79%, 0W input and 15.3W output; C1 reports 5.1V and 3.0A." width="591" height="1280" loading="lazy"></a>
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/input-resumed.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/input-resumed.jpg" alt="23:14: charging at 79.01%, 32.4W input and 15.3W output; C1 still reports 5.1V and 3.0A." width="591" height="1280" loading="lazy"></a>
</div>
<figcaption>Two snapshots three minutes apart: input reported as zero, then 32.4W, while output remained 15.3W. I observed this behaviour with external power connected; these screenshots are not a continuous trace of what happened between them.</figcaption>
</figure>

The power readings were puzzling too. With the charger I identified as 95W, I observed about 94W when charging the laptop directly. Through the EcoFlow, I also saw the much lower combination captured above: 32.4W input and 15.3W output. This wasn't a controlled comparison at identical laptop charge levels, workloads and temperatures, so it doesn't establish a fixed output cap.

There is another useful clue in the screenshots: C1 reports 5.1V at 3.0A in both low-output snapshots. In the earlier 30.3W output screenshot, it reported 20.2V at 1.5A. The displayed output voltage changed as well as the wattage. Logging the Mac's negotiated USB-PD information alongside these readings is one of my next tests.

I can't yet say whether the input interruptions come from a charging policy, temperature, negotiation, or a firmware problem. Nor does the gap between input and output tell me exactly how much is going into the battery.

## More readings, more questions

The interface gives me enough information to notice these changes, but not enough to explain them.

When I removed the laptop during another pass-through test, the bank briefly displayed about 94W input at 80.01%, then settled down and stopped charging. I couldn't tell whether that was a real transient or readings updating at different times. Similarly, “Charging” and a remaining charging time are confusing when the reported battery percentage is sitting at its configured limit while a laptop receives power.

I would like it to distinguish charging the battery from supplying external devices, and show the battery's own net charging or discharging power. That would be more useful than a second decimal place on the percentage.

<details>
<summary>Two more readings from the investigation</summary>

<figure class="rapid-evidence">
<div class="rapid-pair">
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/96w-input.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/96w-input.jpg" alt="26.27% battery, 96W input, no output; C2 reports 19.2V and 5.0A." width="591" height="1280" loading="lazy"></a>
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/80-percent-pass-through.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/80-percent-pass-through.jpg" alt="80.01% battery, 31.6W input and 30.3W output, with a Charging label." width="591" height="1280" loading="lazy"></a>
</div>
<figcaption>The app did report 96W input during an earlier charging test. The other screenshot shows simultaneous input and output at 80.01%, although a single image cannot establish how long that state lasted.</figcaption>
</figure>

</details>

Stable battery percentage also doesn't prove electrical battery bypass. It tells me about the reported state of charge over an observation period, not whether small charge and discharge cycles are occurring inside.

That caution applies to my earlier SHARGE post too. I called its pass-through a real bypass based on the energy counters and my interpretation of what they measured. I haven't independently verified its internal power path. Here, I'm comparing the behaviour I experience on the desk, not claiming to have established either device's circuit design.

## The setting I still want

I bought the EcoFlow because its software offered more control. So far, the SHARGE has felt more dependable in my desk setup. If it had a charge-protection setting, I would probably just keep using it.

The EcoFlow can enforce the upper limit, and I have seen it power the laptop while staying around 80%. I have also seen the limit fail temporarily and input disappear while the battery takes over. I want to record several hours of operation, repeat the threshold test, and compare direct charging with the EcoFlow in the path under similar conditions. Independent input and output meters would help separate real power changes from app telemetry.

For £47.50, there is plenty here to explore. But I wanted something I could leave on the desk and trust. Once a power bank has settings and firmware updates, getting those behaviours right becomes as much a part of the product as its ports and battery.
