---
title: "When a Power Bank Becomes a Software Product"
date: 2026-12-04
time: "00:33"
tags:
  - hardware
  - usb-c
excerpt: |
  I bought an EcoFlow RAPID Pro to keep my desk powered without holding its battery at 100%. The 80% limit turned out to be less straightforward than I expected.
---

In [my previous post](/posts/a-power-bank-as-a-desk-power-router/), I used a SHARGE HyperTower 170W between the wall charger and my desk devices. It worked well, but I wanted one more setting: a limit that would stop its battery sitting at 100% all day.

The EcoFlow RAPID Pro 20,000mAh / 230W offered that, plus an app, per-port readings and firmware updates. I bought one for £47.50 on Amazon UK. I expected to set a limit and leave it alone. Instead, I found myself debugging a power bank... I know right? 🤣

[[toc]]

## The 80% limit worked, then overshot

I enabled battery health management and set the limits to 20% and 80%. The app says charging or discharging will stop at those limits. I haven't tested the lower one. The upper limit cannot go below 80%, so my preferred desk setting of 50–60% wasn't available.

At first, the 80% limit worked. After I updated to firmware 6.1.0.1, I saw charging continue past it.

![Battery health management enabled, with a 20% discharge limit and 80% charge limit.](/assets/images/when-a-power-bank-becomes-a-software-product/charge-limits.jpg)

![The battery at 80.86%, with 25.7 W input and no output.](/assets/images/when-a-power-bank-becomes-a-software-product/charging-above-limit.jpg)

I discharged it to about 79%, then reconnected the charger. This time it reached 80% and stopped taking input.

The same issue happened the next time, and the same procedure—discharging below the threshold, then recharging—fixed it again. To me, that looks like an internal state-management issue, though I have not established the root cause.

## Then the input started disappearing

After that recovery, I saw about 56 W coming in and 52 W going to the laptop, while the percentage stayed at 80.01%. That looked like the desk setup I wanted.

Later, with the charger still connected, the percentage fell to 78–79% and rose back to 80%. Sometimes the app showed zero input while the laptop was still receiving power. It looked as though the battery was taking over.

![At 23:11, the app showed 0 W input and 15.3 W output, with the battery at 79%.](/assets/images/when-a-power-bank-becomes-a-software-product/input-stopped.jpg)

![At 23:14, input had returned to 32.4 W while output was still 15.3 W.](/assets/images/when-a-power-bank-becomes-a-software-product/input-resumed.jpg)

Those screenshots are three minutes apart, not a continuous record. They show input disappearing and returning, but cannot tell me what happened in between.

## The app shows power, but leaves me guessing

I like being able to see each port's power, voltage and current. But the readings don't always explain what the battery itself is doing.

During another pass-through test, I unplugged the laptop and briefly saw about 94 W input at 80.01%. Input then settled down and stopped. I couldn't tell whether that was a real burst of power or readings updating at different times.

The app also says “Charging” and gives a remaining charging time while the percentage sits at its limit and the laptop receives power. I would rather see a clear distinction between charging the battery and supplying a device, plus the battery's own net charging or discharging power.

<details>
<summary>Two more app screenshots</summary>

![An earlier test showed 96 W input at 26.27%, with no output connected.](/assets/images/when-a-power-bank-becomes-a-software-product/96w-input.jpg)

![The app showed 31.6 W input and 30.3 W output at 80.01%, alongside a Charging label.](/assets/images/when-a-power-bank-becomes-a-software-product/80-percent-pass-through.jpg)

</details>

## 4 December 2026: a closer look over Bluetooth

I wrote my own [Python utility](https://github.com/NicholasClooney/project-ecoflow) to watch, monitor and log the power bank’s data over Bluetooth Low Energy (BLE). I used it to record just under five minutes on the same firmware. The limit was still 80%, with external power on C2 and the built-in C1 cable supplying a MacBook Pro.

Reported input repeatedly stopped and returned. Output continued in every complete sample group.

The clearest zero-input interval lasted **about 109 seconds**. During it, the bank reported an average output of **28 W**, delivering about **0.86 Wh**. That is roughly **1.2 percentage points** of its [nominal 72 Wh capacity](https://us.ecoflow.com/products/ecoflow-rapid-pro-power-bank-20000mah-230w-100w-built-in-cable), while the reported battery percentage fell by only **0.01 percentage points**. The nominal-capacity calculation is an estimate, not an exact measure of actual capacity lost.

**Later, in a separate episode**, I also saw 0 W on the charger's own screen while my BLE display said Discharging. That was a separate observation, not an external measurement of the 109-second interval.

To me, the numbers do not add up.

<details>
<summary>Recording and calculation details</summary>

The recording lasted 4m52s on 4 December 2026. Times below are UTC (London time on this date).

| Time | State | Duration | Input | Output | Reported battery |
| --- | --- | --- | --- | --- | --- |
| 17:03:45–17:04:35 | Discharging (1) | 50 s | 0 W | 14.0–50.2 W | ~79.999% |
| 17:04:35–17:06:12 | Charging (2) | 1m37s | 1.0–94.5 W | 2.0–56.2 W | ~80.019% |
| 17:06:12–17:08:01 | Discharging (1) | 1m49s | 0 W | 12.0–44.2 W | 80.009%→79.999% |
| 17:08:01–17:08:37 | Charging (2) | 36s | 1.0–56.8 W | 12.1–46.2 W | 80.009%–80.019% |

For the longer zero-input interval, I multiplied each output-power reading by the time until the next reading and summed the results: about 0.86 Wh. Dividing by 72 Wh gives about 1.2%; the reported battery percentage fell from 80.009% to 79.999%, a change of 0.01 percentage points.

</details>

## 5 December 2026: I made myself a dashboard

I wanted some data behind my hunches, so the little Python utility has grown into a [terminal and Web board](https://github.com/NicholasClooney/project-ecoflow). Also, this is fun. With AI helping me build it, “I wish I could see that” turns into something I can try surprisingly quickly.

It runs on macOS, tested with my RAPID Pro P511. One BLE collector feeds both views: battery percentage, temperature, charge limit, total power and each port's voltage, current and power. Missing readings stay as dashes rather than becoming zero. There are Discharging counts and durations, optional detailed recording, and English/Chinese and theme choices in the Web view. It watches while it is running; it isn't an unattended 24-hour recorder. The Bluetooth groundwork comes from [rabits/ha-ef-ble](https://github.com/rabits/ha-ef-ble).

These are two separate snapshots of the current interface, not records of the 4 December cycling or the observations below.

![Web board showing 69.9% battery, 25°C, 94 W input and 36.1 W output, with individual USB-C port readings.](/assets/images/when-a-power-bank-becomes-a-software-product/ble-board-web.png)

*The Web view: the battery and power flow at a glance.*

![Terminal board showing 70.9% battery, 26°C, 94 W input and 18 W output, with monitoring counters and recording off.](/assets/images/when-a-power-bank-becomes-a-software-product/ble-board-terminal.png)

*The terminal view, captured separately: the same board without leaving the terminal.*

## 5 December 2026: two more things to watch

Last night I unplugged **all the cables** with the bank showing **80%**. By morning it showed **63.4%**, a drop of **16.6 percentage points**. That is quite a change for something sitting unplugged. I don't yet know how much was standby drain and how much was the battery estimate catching up; I haven't measured an overnight energy loss.

In another observation, the bank reported **48°C** while C1 supplied the Mac at only about **15 W at 5 V**. Bypassing the bank and connecting the charger directly, I saw about **53 W going into the Mac's battery**. Heat is one possibility, but I haven't separated it from power negotiation or allocation yet.

I also caught the bank saying Charging with **31.6 W in and 38.6 W out**. That label clearly isn't enough to tell me whether the cells are gaining energy.

One welcome change: since the last blog update, I haven't seen the old zero-input/Discharging cycles again. I haven't logged the whole period, so I'm not calling it fixed. For now, the board gives me a better way to notice what happens next.

## 5 December 2026: keeping the SHARGE, returning the EcoFlow

I went back to the SHARGE HyperTower for another run, with the charger on C3 and the Mac on C2. The [full readings are in the SHARGE post](/posts/a-power-bank-as-a-desk-power-router/); its earlier tests used C1 for the Mac.

| SHARGE observation | Result |
| --- | --- |
| Charge while supplying the Mac | 66% → 93% |
| C3 input | 95+ W → 20–25 W |
| C2 output | Observed 20–40 W |
| Bank temperature | 19°C initially; highest recorded 31°C |
| After disconnecting input | 93% → 78%; cumulative output +12 Wh |
| My decision | Keep SHARGE; return EcoFlow |

These were manual spot readings, each timed in the table in the SHARGE post, taken under similar desk-use conditions to the EcoFlow test. While connected, the SHARGE's cumulative counters increased by 38 Wh in and 1 Wh out; after disconnecting input, they increased by 0 Wh in and 12 Wh out. Those are counter changes.

The SHARGE feels much better built for charging and power delivery. Pass-through felt dependable, and I was satisfied with its temperatures in this test. **I'm keeping it and will return the EcoFlow.** I still like the EcoFlow's BLE access, data monitoring and healthy charge limits, but those features haven't outweighed the charging experience on my desk.

## The setting I still want

I bought the EcoFlow for more control. I still wish the SHARGE had a charge-protection setting, but I have decided to keep it anyway.

I wanted to set an 80% limit and leave it on my desk. But the EcoFlow sometimes charged past that limit, or stopped taking power from the charger while still powering my laptop. That inconsistency cost me confidence in it.

EcoFlow has more features, but I need reliable power first. SHARGE does that better, so I’m keeping it and returning the EcoFlow.

## 26 December 2026: the SHARGE stops short of 100% after all

The limit I bought the EcoFlow for may have been in the SHARGE all along. Twice now, while it was being charged and charging my laptop at the same time, it stopped at around 80% or 90% and the screen said pass-through. It stayed at about 35 to 36°C. There's no setting for it, and SHARGE's documentation doesn't mention it, so this is only what I've seen. The [details are in the SHARGE post](/posts/a-power-bank-as-a-desk-power-router/#26-december-2026%3A-it-stops-short-of-100%25-on-its-own).

I'm really happy I kept it. 😊
