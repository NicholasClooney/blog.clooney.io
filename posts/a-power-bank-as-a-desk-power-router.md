---
title: "A Power Bank as a Desk Power Router"
date: 2026-12-03
time: "10:30"
tags:
  - macos
  - hardware
  - usb-c
excerpt: |
  I keep my SHARGE HyperTower 170W power bank plugged in on my desk, between the charger
  and everything else. It routes power to my Mac and acts as a small UPS.
  Here is how I read what it negotiates from macOS, the three power ceilings
  I hit, and what leaving it plugged in costs the battery.
---

I have a [SHARGE HyperTower 170W](https://9to5toys.com/2026/04/20/sharge-hypertower-170w-25000mah-power-bank-debuts-launch-deal/) power bank that never leaves my desk. It sits between the wall charger and my MacBook Pro, and it ended up teaching me more about USB-C Power Delivery than I expected.

[[toc]]

<style>
  .pbr-figure { margin: 1.75rem 0; text-align: center; }
  .pbr-figure figcaption { margin-top: 0.75rem; font-size: 0.9em; opacity: 0.8; }
  .pbr-device, .pbr-device * { box-sizing: border-box; margin: 0; padding: 0; line-height: 1.1; letter-spacing: normal; text-transform: none; }
  .pbr-device {
    display: inline-block; width: 100%; max-width: 19rem; padding: 0.9rem;
    background: linear-gradient(160deg, #2f3033, #1c1d1f); border-radius: 1.4rem;
    border: 1px solid rgba(255, 255, 255, 0.12); box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25);
    text-align: left; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 16px;
  }
  .pbr-screen { background: #050505; border-radius: 0.6rem; padding: 1.1rem 1rem; color: #f4f4f4; }
  .pbr-screen small { font-size: 0.68em; font-weight: inherit; }

  /* Home screen */
  .pbr-home-top { display: flex; align-items: center; justify-content: space-between; }
  .pbr-percent { font-size: 3.1rem; font-weight: 800; color: #fff; }
  .pbr-percent small { font-size: 0.5em; font-weight: 800; }
  .pbr-bolt { width: 2.4rem; height: 2.4rem; color: #c8f230; filter: drop-shadow(0 0 4px rgba(200, 242, 48, 0.5)); }
  .pbr-status { display: flex; flex-wrap: wrap; gap: 0.35rem 0.7rem; margin-top: 0.5rem; font-size: 0.85rem; font-weight: 600; }
  .pbr-status span { display: inline-flex; align-items: center; gap: 0.3rem; white-space: nowrap; }
  .pbr-dot { display: inline-flex; align-items: center; justify-content: center; width: 1rem; height: 1rem; border-radius: 50%; background: #c8f230; color: #050505; }
  .pbr-dot svg { width: 0.65rem; height: 0.65rem; }
  .pbr-scale { display: flex; justify-content: space-between; margin-top: 1.4rem; font-size: 0.72rem; font-weight: 700; }
  .pbr-track { margin-top: 0.4rem; height: 3.4rem; border-radius: 0.6rem; background: #2c2d2e; overflow: hidden; }
  .pbr-fill { height: 100%; border-radius: 0.6rem; background: #c8f230; box-shadow: 0 0 12px rgba(200, 242, 48, 0.55); }

  /* Port list */
  .pbr-ports { display: grid; gap: 0.4rem; }
  .pbr-port { display: flex; align-items: center; gap: 0.4rem; padding: 0.25rem 0.3rem 0.25rem 0.5rem; border-radius: 0.4rem; color: #1a1a1a; }
  .pbr-port-name { flex: 0 0 2.1rem; font-size: 1.55rem; font-weight: 500; }
  .pbr-port-band { flex: 1; display: flex; gap: 0.35rem; justify-content: space-between; padding: 0.25rem; border-radius: 999px; }
  .pbr-pill { flex: 1; text-align: center; padding: 0.3rem 0.35rem; border-radius: 999px; font-size: 0.85rem; font-weight: 500; white-space: nowrap; }
  .pbr-port.is-on { background: #d6f53a; }
  .pbr-port.is-on .pbr-port-band { background: #b9e60f; }
  .pbr-port.is-on .pbr-pill { background: #e9f9a6; }
  .pbr-port.is-off { background: #e2e8e8; }
  .pbr-port.is-off .pbr-port-band { background: #b8bfbf; }
  .pbr-port.is-off .pbr-pill { background: #eef2f2; }

  /* Stats */
  .pbr-accum { display: grid; grid-template-columns: 1fr 1fr; gap: 0.2rem 0.5rem; padding: 0.55rem 0.6rem; border-radius: 0.45rem; background: #3a3d3f; }
  .pbr-accum-label { font-size: 0.8rem; font-weight: 700; color: #c8f230; }
  .pbr-accum-value { margin-top: 0.8rem; font-size: 1.35rem; font-weight: 800; color: #fff; }
  .pbr-tiles { display: grid; grid-template-columns: 1fr 1fr; gap: 0.5rem; margin-top: 0.5rem; }
  .pbr-tile { display: flex; flex-direction: column; justify-content: space-between; min-height: 7.5rem; padding: 0.55rem 0.6rem; border-radius: 0.45rem; color: #1f2410; }
  .pbr-tile-label { font-size: 0.8rem; font-weight: 500; }
  .pbr-tile-value { font-size: 1.3rem; font-weight: 400; }
  .pbr-tile.is-pale { background: #ecf8bd; }
  .pbr-tile.is-lime { background: #c8f230; box-shadow: 0 0 10px rgba(200, 242, 48, 0.35); }
</style>

## The setup, and why

The chain is simple: wall charger into the power bank, power bank into the things on my desk. My MacBook Pro (Mac16,6) hangs off port C1 with the bank's own cable.

I wanted two things from it. First, one box that routes power to several desk devices. Second, a small UPS: if the wall power goes, or I unplug the charger to take it somewhere, the Mac and everything else keep running from the bank's battery.

The bank has a small screen, and it says what it is doing. While the charger is plugged in, it reports pass-through.

<figure class="pbr-figure">
  <div class="pbr-device">
    <div class="pbr-screen" role="img" aria-label="Power bank home screen: 99%, a lime bolt icon, Pass Through, timer 00h 03m, and a battery bar on a 0 to 100 scale filled almost to the end.">
      <div class="pbr-home-top">
        <div class="pbr-percent">99<small>%</small></div>
        <svg class="pbr-bolt" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14.5 1 5 13.5h6L8.5 23 19 9.5h-6.2L14.5 1Z" /></svg>
      </div>
      <div class="pbr-status">
        <span><span class="pbr-dot"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14.5 1 5 13.5h6L8.5 23 19 9.5h-6.2L14.5 1Z" /></svg></span>Pass Through</span>
        <span><span class="pbr-dot"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="3" /><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" /></svg></span>00h 03m</span>
      </div>
      <div class="pbr-scale"><span>0</span><span>50</span><span>100</span></div>
      <div class="pbr-track"><div class="pbr-fill" style="width: 99%;"></div></div>
    </div>
  </div>
  <figcaption>The home screen with the charger plugged in: 99% and in pass-through mode.</figcaption>
</figure>

## Reading PD negotiation on macOS

My first instinct was `system_profiler SPUSBDataType`. The bank isn't there, and that is expected. It only talks USB Power Delivery to the Mac, not USB data, so it never shows up as a USB device.

The negotiation lives in the battery's IORegistry entry instead:

```sh
ioreg -r -c AppleSmartBattery -w0 | grep AdapterDetails
```

`pmset -g adapter` and `system_profiler SPPowerDataType` show a summary of the same thing.

In `AdapterDetails`, the fields that matter are:

- `UsbHvcMenu`: every PDO (voltage and current step) the power source offers.
- `Watts` and `Current`: the step the Mac actually picked.
- `Description = "pd charger"`, and `AdapterID = 0`, which means a third-party adapter.

The key point is that the Mac can only pick from the menu. When the power won't go up, look at the top step of the menu first. If the top step is low, the limit is on the power source side, not the Mac.

## The three ceilings

I saw the Mac settle at three different levels, depending on what else was plugged into the bank.

**30W.** The top step was 20V at 1.5A. Another device was plugged into C2. It had already finished charging, but C2 still held a share of the bank's power budget.

**65W.** The top step was 20V at 3.25A. This was pass-through: the bank was charging itself from C3 at the same time, and that caps the output at 65W.

Here are both captures, pretty-printed with line breaks. The values are unchanged.

```text
# 30W: C2 also plugged in
"AdapterDetails" = {
  "IsWireless"=No,
  "AdapterID"=0,
  "AdapterVoltage"=20000,
  "FamilyCode"=18446744073172697098,
  "AdapterPowerTier"=1,
  "Watts"=30,
  "UsbHvcHvcIndex"=4,
  "Current"=1500,
  "PMUConfiguration"=1500,
  "UsbHvcMenu"=(
    {"Index"=0,"MaxCurrent"=3000,"MaxVoltage"=5000},
    {"Index"=1,"MaxCurrent"=3000,"MaxVoltage"=9000},
    {"Index"=2,"MaxCurrent"=2500,"MaxVoltage"=12000},
    {"Index"=3,"MaxCurrent"=2000,"MaxVoltage"=15000},
    {"Index"=4,"MaxCurrent"=1500,"MaxVoltage"=20000}
  ),
  "Description"="pd charger"
}

# 65W: pass-through, C3 charging the bank
"AdapterDetails" = {
  "IsWireless"=No,
  "AdapterID"=0,
  "AdapterVoltage"=20000,
  "FamilyCode"=18446744073172697098,
  "AdapterPowerTier"=2,
  "Watts"=65,
  "UsbHvcHvcIndex"=4,
  "Current"=3250,
  "PMUConfiguration"=3250,
  "UsbHvcMenu"=(
    {"Index"=0,"MaxCurrent"=3000,"MaxVoltage"=5000},
    {"Index"=1,"MaxCurrent"=3000,"MaxVoltage"=9000},
    {"Index"=2,"MaxCurrent"=3000,"MaxVoltage"=12000},
    {"Index"=3,"MaxCurrent"=3000,"MaxVoltage"=15000},
    {"Index"=4,"MaxCurrent"=3250,"MaxVoltage"=20000}
  ),
  "Description"="pd charger"
}
```

The difference is the top PDO, index 4 at 20V: `MaxCurrent` goes from 1500 to 3250. The Mac picks that step both times. It just gets a bigger one when the bank offers it.

The 3.25A also says something about the cable. Anything above 3A needs a cable with an e-marker chip (a 5A cable). Without one, the limit is 3A, which is 60W at 20V. So the cable is not the bottleneck here.

<figure class="pbr-figure">
  <div class="pbr-device">
    <div class="pbr-screen" role="img" aria-label="Power bank port screen. C1: 24W, 20V 1.4A, lit lime. C2: 0W, 0V 0.0A, grey. C3: 33W, 20V 1.4A, lit lime. A: 0W, 0V 0.0A, grey.">
      <div class="pbr-ports">
        <div class="pbr-port is-on"><span class="pbr-port-name">C1</span><span class="pbr-port-band"><span class="pbr-pill">24<small>W</small></span><span class="pbr-pill">20<small>V</small>1.4<small>A</small></span></span></div>
        <div class="pbr-port is-off"><span class="pbr-port-name">C2</span><span class="pbr-port-band"><span class="pbr-pill">0<small>W</small></span><span class="pbr-pill">0<small>V</small>0.0<small>A</small></span></span></div>
        <div class="pbr-port is-on"><span class="pbr-port-name">C3</span><span class="pbr-port-band"><span class="pbr-pill">33<small>W</small></span><span class="pbr-pill">20<small>V</small>1.4<small>A</small></span></span></div>
        <div class="pbr-port is-off"><span class="pbr-port-name">A</span><span class="pbr-port-band"><span class="pbr-pill">0<small>W</small></span><span class="pbr-pill">0<small>V</small>0.0<small>A</small></span></span></div>
      </div>
    </div>
  </div>
  <figcaption>The port screen during pass-through. C1 feeds the Mac, C3 takes power in from the charger, and C2 and the USB-A port are idle.</figcaption>
</figure>

**100W.** With the C3 input unplugged and only C1 in use, the single port ran at its full 100W. I read this one off the power bank's screen rather than capturing it on the Mac.

So if I want the Mac to charge as fast as possible, I plug in C1 and nothing else. In pass-through, 65W is the most I get. That seems to be normal: one roundup of [100W power banks](https://mercury-pc.com/best-power-banks-with-100w-usb-c-output/) found most of them drop to 30 to 65W in pass-through.

## Is pass-through a real bypass?

This is the part where the AI I was working with got it wrong, and I got it right.

A power bank can do pass-through in two ways. It can send the input straight to the outputs. Or it can push everything through its own battery, charging and draining it at the same time. The second way wears the battery out fast if you leave it plugged in all day.

The bank keeps two counters on its stats screen. `Accum.In` is the energy that came in from outside. `Accum.Out` is the energy that left the battery.

<figure class="pbr-figure">
  <div class="pbr-device">
    <div class="pbr-screen" role="img" aria-label="Power bank stats screen: Accum.In 573Wh, Accum.Out 319Wh, Cycles 3X, Temp 32°C or 89°F.">
      <div class="pbr-accum">
        <span class="pbr-accum-label">Accum.In</span>
        <span class="pbr-accum-label">Accum.Out</span>
        <span class="pbr-accum-value">573Wh</span>
        <span class="pbr-accum-value">319Wh</span>
      </div>
      <div class="pbr-tiles">
        <div class="pbr-tile is-pale"><span class="pbr-tile-label">Cycles</span><span class="pbr-tile-value">3X</span></div>
        <div class="pbr-tile is-lime"><span class="pbr-tile-label">Temp</span><span class="pbr-tile-value">32°C<br />89°F</span></div>
      </div>
    </div>
  </div>
  <figcaption>The stats screen: 573Wh in, 319Wh out of the battery, 3 cycles, 32°C.</figcaption>
</figure>

While I kept it plugged in, `Accum.In` went from somewhere around 300 to 400Wh up to 570Wh. `Accum.Out` stayed at about 300 to 320Wh the whole time.

The AI first read `Accum.Out` as the total output of all ports. From that, it concluded the bank was draining its battery and topping it back up the whole time. That was wrong. `Accum.Out` only counts what came out of the battery, and it was barely moving.

The battery holds only about 90Wh (25,000mAh at 3.6V). It can't absorb a couple of hundred watt-hours of difference. So most of the energy went from the input straight to my devices without touching the battery. The pass-through is a real bypass.

It matches what the bank does on its own: it charges itself to 100%, stops, and keeps passing power through.

## The battery cost of leaving it plugged in

A real bypass means charge cycles are not the problem. What is left is calendar ageing: a lithium battery ages even when it is not used, and it ages faster when it is full and warm.

- **State of charge.** At full charge each cell sits at about 4.2V. The electrolyte oxidises and the SEI layer grows faster there.
- **Temperature.** A rule of thumb is that every 10°C or so roughly doubles the ageing rate.

Full and hot together is the worst case. After 12 hours plugged in, mine stays at about 32°C. That is fine. Above 40°C is where I would start to worry.

So the real cost is a battery that sits at 100% for a long time. For a desk router that doubles as a backup battery, I can live with that. I'll keep an eye out for swelling.

There is another option: a smart plug on a timer that cycles the bank between 30% and 90%. For a power bank without a real bypass, one that keeps topping itself up at the top, that is clearly better than leaving it plugged in. For one with a real bypass like this one, it is a trade-off. The average charge level goes down, but you add cycles.

## Alternatives with a charge limit

The clean fix would be a compact power bank with USB-C input and a charge limit. I looked for one.

- **EcoFlow RAPID Pro 20000mAh / 230W** (with a built-in 100W cable). The [user manual](https://manuals.ecoflow.com/redirect?to=%2Fproduct%2Frapid-pro-power-bank-100w%3Flang%3Den_US) says that with Healthy Charging Mode on (in the device settings or the app), you can set a charge limit and a discharge limit, and it supports pass-through. This is the closest match. The manual doesn't say what range you can set. ([store page](https://us.ecoflow.com/collections/all-products-exclude-delta-3-series/products/ecoflow-rapid-pro-power-bank-20000mah-230w-100w-built-in-cable), and the related [RAPID Pro X](https://www.sunrun.com/products/ecoflow/rapidprox)). I couldn't find the same in the docs for the 27650mAh / 300W model.
- **[Anker Prime 26K 300W](https://anker.ph/products/anker-prime-26250mah-300w-power-bank).** The app shows battery health and lets you adjust each port's output. I found nothing showing a charge limit. The "80% Care Mode" some buying guides mention is not in Anker's own material, and "80% in 40 minutes" is a charging speed, not a limit.
- **[Anker SOLIX C300 DC](https://anker.com/uk/products/a17260z1).** A bigger power station with 140W USB-C input. The specs say it doesn't support UPS, and a [review](https://the-gadgeteer.com/2024/11/26/anker-solix-c300-dc-portable-power-station-review/) specifically complains about the missing 80% limit.
- **LiFePO4 instead**, such as the [Ionic GenBox 100](https://ionicbatteries.com/product/genbox-100-portable-power-bank/): 100W USB-C in and out, under 100Wh. LiFePO4 copes better with sitting at full charge. But it has a single built-in cable, so it can't be a multi-port router.

That was my setup when I first wrote this: the HyperTower stayed at 100%, passing power through. After trying the EcoFlow, I came back to the SHARGE; the follow-up below explains why.


## 5 December 2026: keeping the SHARGE

After [trying the EcoFlow RAPID Pro](/posts/when-a-power-bank-becomes-a-software-product/), I ran the SHARGE again with the charger on **C3 and the Mac on C2**. The earlier observations in this article used C1 for the Mac, so these are different port configurations.

These are manual spot readings, in order, each with the time I sent it (Europe/London, GMT). A dash means I did not record that value, not zero. The Wh columns are the screen's cumulative counters, not energy used during each row.

| Time (GMT, Europe/London) | Bank charge | C3 input (W) | C2 output (W) | Cumulative input (Wh) | Cumulative output (Wh) | Bank temperature (°C) | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 13:59 | 66% | 95+ | 33 | 639 | 371 | 19 | Screen said Passthrough |
| 14:00 | 68% | — | About 30, briefly 20 | — | — | 20 | |
| 14:10 | 78% | 80–85 | 20–30 | 653 | 371 | 26 | |
| 14:33 | 90% | 42–50 | 20–30 | 670 | 371 | 31 | |
| 15:13 | 93% | 20–25 | 20–40 | 677 | 372 | 31 | Before disconnecting input |
| 15:36 | 78% | Disconnected | 20–30 | 677 | 384 | 30 | Final reading |

With input connected, the bank went from 66% to 93% while supplying the Mac. The input counter rose by **38 Wh**, while the output counter rose by **1 Wh**. After I disconnected input, charge fell from 93% to 78%; the input counter stayed put (**+0 Wh**) and the output counter rose by **12 Wh**. That distinction is useful to know.

I also saw 50–60 W in iStat's adapter-power field. After I disconnected the charging input, iStat showed 100 W of available adapter capacity while the bank was supplying the Mac. That is the capacity available to the Mac, not the draw on C2. The C2 figures above are the actual output readings I observed on the bank.

Under similar desk-use conditions, the SHARGE felt much better built for charging and power delivery. Pass-through felt dependable, and its temperatures were satisfactory: 19°C at the first reading, peaking at 31°C among the readings I took.

**I'm keeping the SHARGE and will return the EcoFlow.** I still like the EcoFlow's BLE access, data monitoring and healthy charge limits. Those are features I wish the SHARGE had. But the charging experience matters more to me, and this is the one I want to keep using.

## 26 December 2026: it stops short of 100% on its own

After using it for a while longer, I've now seen something twice. With the charger plugged in and the bank charging my laptop at the same time, it didn't charge itself to 100%. It stopped at around 80% or 90%, and the screen said pass-through. That's different from when I first wrote this, when it topped itself up to 100%. It wasn't overheating either: about 35 to 36°C.

So even though there's no setting for it, there seems to be some smartness built in. I checked whether SHARGE documents this. The FAQ on its [product page](https://sharge.com/products/hypertower-170w-power-bank) only says when pass-through is allowed: the battery has to be above 50% and the input at least 65W. It says nothing about stopping at 80% or 90%. Its [user manual page](https://sharge.com/pages/user-manual) has no manual for this model, and I couldn't find a review that reports the same thing. So this is what I've seen on my desk, not a documented feature.

It's a bit weird that it doesn't tell you. But a bank that routes my desk power, stays cool and doesn't sit at 100% all day is the battery I was looking for. I'm really happy with this purchase. 😊
