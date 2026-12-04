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

These are early observations from one unit, starting on 3 December 2026, with firmware 6.1.0.1 after the update described below. The original numbers come from the device and its app, not an independent USB power meter. A dated BLE follow-up below adds a short recording and a separate later charger-display observation. Reported state of charge (SOC) is an estimate, not a measurement of actual stored energy.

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

After that recovery, I observed roughly 56W input and 52W output to the laptop, with the reported battery level staying at 80.01% during that observation period. That looked like the behaviour I had wanted: power my desk while keeping the bank around its limit. The stable percentage alone could not establish that its stored energy was stable.

It didn't stay that simple. With the charger still connected, I later saw the reported battery level fall to 78–79% and rise back to 80%. At times the app reported no input at all while output continued, which looked like the battery taking over.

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

## 4 December 2026: a BLE follow-up

I recorded just under five minutes with the same firmware, the charge limit still at 80%, external input on C2, and the built-in C1 cable supplying a MacBook Pro. The input repeatedly stopped and returned while output continued in every sampled group.

I aligned SOC, power and battery state by the same BLE frame sequence: 290 complete groups across 292.465 seconds, without interpolating missing fields. The largest gap between complete groups was 1.237 seconds. These are decoded device reports, not calibrated external measurements; the recording format cannot rule out lower-level packet loss or parsing failures.

All times below are UTC. Each interval ends at the first sample of the next state, or at the recording's final sample. Transitions are resolved to roughly one second; the first and last intervals are only partial cycles.

| Interval (UTC) | Duration | Reported state | Input | Output | Reported SOC |
| --- | ---: | --- | ---: | ---: | --- |
| 17:03:45.395–17:04:35.643 | 50.248 s | 1 / Discharging | 0 W | 14.0–50.2 W | 79.999% |
| 17:04:35.643–17:06:12.433 | 96.790 s | 2 / Charging | 1.0–94.5 W | 2.0–56.2 W | 80.019% |
| 17:06:12.433–17:08:01.857 | 109.424 s | 1 / Discharging | 0 W | 12.0–44.2 W | 80.009% → 79.999% |
| 17:08:01.857–17:08:37.860 | 36.003 s | 2 / Charging | 1.0–56.8 W | 12.1–46.2 W | 80.009–80.019% |

“Charging” and “Discharging” are labels inferred from this unit's behaviour, not verified official state definitions. All 159 zero-input groups had state 1; all 131 positive-input groups had state 2. C1 stayed at 20.1–20.2 V with positive delivered output; its protocol power field used a negative sign for output. C2's voltage, current and power fields were absent during zero-input intervals. Missing fields are not an independent measurement of zero voltage. C3/C4 were absent, and the charge-limit field remained 80 throughout.

The longer zero-input interval is the revealing one. Holding each sample's output power until the next sample, including the final interval before input returned, gives **0.861435 Wh over 109.424 seconds**, at a time-weighted mean of **28.341 W** (rounded). Against the [official nominal capacity of 72 Wh](https://us.ecoflow.com/products/ecoflow-rapid-pro-power-bank-20000mah-230w-100w-built-in-cable), that is approximately **1.196 percentage points** of nominal energy capacity. Yet reported SOC fell from **80.009% to 79.999%**, only **0.010 percentage points**.

If the battery supplied all of that output, it would have spent roughly 1.2 percentage points of nominal energy capacity before conversion losses. Nominal capacity is not measured usable capacity, and SOC need not track energy percentage exactly. This is an approximate consistency check, not a calibrated capacity test. Trapezoidal integration gives 0.858746 Wh, so the choice between those two integration methods does not explain the discrepancy. Nor is output during zero-input intervals the session's net battery depletion: input between them can replenish energy.

After analysing this recording, I watched a **later, separate episode** with the limit still at 80%. The charger's own screen also showed 0 W while my BLE display showed Discharging. That supports actual input cessation, subject to the charger's display resolution and accuracy. I did not capture a precise timestamp or a synchronized external meter trace, so it is not an external measurement of the 109-second interval above.

If input really stops and there is no other external supply, continued output must draw energy from the battery. The BLE SOC change was much smaller than the energy implied by the recorded output; it did not plausibly track short-term consumption here and cannot establish that stored energy stayed at 80%.

I still don't know why input stops, how SOC is calculated, or how the internal power path is arranged. Delayed or filtered SOC, behaviour near the upper limit, or an incomplete interpretation of the decoded field remain possible. This does not establish fabricated percentages, a firmware defect, or a physical battery bypass; I have not measured cell-side power. [EcoFlow's FAQ](https://www.ecoflow.com/us/support/faq?category=ecoflow-rapid-pro-power-bank-20-000mah-230w-100w-built-in-cable) supports pass-through charging with a charger rated at least 20 W and input exceeding output for full-load operation. I do not read that as a guarantee of continuous input or zero cell cycling at a configured limit.

The next comparison is to raise the limit to 90% while SOC is still near 80%, keeping the same supply and load, and see whether input cycling persists. **I have not performed that comparison yet.** It would test the association with the upper limit, not settle SOC accuracy or prove a bypass path.

## The setting I still want

I bought the EcoFlow because its software offered more control. So far, the SHARGE has felt more dependable in my desk setup. If it had a charge-protection setting, I would probably just keep using it.

The EcoFlow has stopped charging at the configured upper limit, and I have seen it power the laptop while reporting around 80%. I have also seen the reported level overshoot the limit and input disappear while output continues. The follow-up makes it harder to treat a steady percentage as evidence of steady stored energy. I want to record several hours of operation, repeat the threshold test, and compare direct charging with the EcoFlow in the path under similar conditions. Independent input and output meters would help separate real power changes from app telemetry.

For £47.50, there is plenty here to explore. But I wanted something I could leave on the desk and trust. Once a power bank has settings and firmware updates, getting those behaviours right becomes as much a part of the product as its ports and battery.
