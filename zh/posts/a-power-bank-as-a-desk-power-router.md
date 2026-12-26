---
title: "把充电宝当作桌面电源路由器"
date: 2026-12-03
time: "10:30"
tags:
  - macos
  - hardware
  - usb-c
excerpt: |
  我的 SHARGE HyperTower 170W 充电宝一直插在桌上，夹在充电器和其他设备之间。它给 Mac 分配电力，也充当一个小 UPS。这篇写我怎么在 macOS 上看它协商出的功率、我遇到的三个功率上限，以及一直插着对电池的代价。
---

我有一个 [SHARGE HyperTower 170W](https://9to5toys.com/2026/04/20/sharge-hypertower-170w-25000mah-power-bank-debuts-launch-deal/) 充电宝，从来没离开过我的桌子。它夹在墙上的充电器和我的 MacBook Pro 之间，结果教会了我比预想中更多的 USB-C Power Delivery 知识。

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

## 这样接，以及为什么

连接方式很简单：墙上的充电器接充电宝，充电宝再接桌上的各种设备。我的 MacBook Pro（Mac16,6）用充电宝自带的线接在 C1 口上。

我想要它做两件事。第一，用一个盒子给桌上的多台设备分配电力。第二，当一个小 UPS：如果墙上断电，或者我拔下充电器带走，Mac 和其他设备都能继续靠充电宝的电池运行。

充电宝有一块小屏幕，会显示它在做什么。插着充电器的时候，它显示的是直通。

<figure class="pbr-figure">
  <div class="pbr-device">
    <div class="pbr-screen" role="img" aria-label="充电宝主屏：99%，一个青柠色闪电图标，Pass Through，计时 00h 03m，以及 0 到 100 刻度上几乎充满的电量条。">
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
  <figcaption>插着充电器时的主屏：99%，处于直通模式。</figcaption>
</figure>

## 在 macOS 上读取 PD 协商结果

我的第一反应是 `system_profiler SPUSBDataType`。充电宝不在里面，这是正常的。它和 Mac 之间只走 USB Power Delivery，不走 USB 数据，所以永远不会作为 USB 设备出现。

协商结果在电池的 IORegistry 条目里：

```sh
ioreg -r -c AppleSmartBattery -w0 | grep AdapterDetails
```

`pmset -g adapter` 和 `system_profiler SPPowerDataType` 会显示同样内容的摘要。

在 `AdapterDetails` 里，重要的字段是：

- `UsbHvcMenu`：电源提供的每一个 PDO（电压和电流档位）。
- `Watts` 和 `Current`：Mac 实际选中的档位。
- `Description = "pd charger"`，以及 `AdapterID = 0`，表示第三方适配器。

关键在于，Mac 只能从这个菜单里挑。功率上不去的时候，先看菜单的最高档。如果最高档就很低，限制在电源那一边，不是 Mac 的问题。

## 三个功率上限

根据充电宝上还插着什么，我看到 Mac 停在三个不同的功率。

**30W。** 最高档是 20V 1.5A。C2 口还插着另一台设备。它已经充完了，但 C2 仍然占着充电宝的一份功率分配。

**65W。** 最高档是 20V 3.25A。这时是直通：充电宝同时在从 C3 给自己充电，这会把输出压到 65W。

下面是两次抓取的输出，加了换行方便阅读，数值没有改动。

```text
# 30W：C2 也插着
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

# 65W：直通，C3 在给充电宝充电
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

区别在最高的 PDO，也就是 20V 的第 4 档：`MaxCurrent` 从 1500 变成 3250。两次 Mac 选的都是这一档，只是充电宝给得多的时候，这一档更大。

3.25A 也说明了线的情况。超过 3A 需要带 e-marker 芯片的线（5A 线）。没有 e-marker 的话上限是 3A，也就是 20V 下 60W。所以线不是瓶颈。

<figure class="pbr-figure">
  <div class="pbr-device">
    <div class="pbr-screen" role="img" aria-label="充电宝端口页面。C1：24W，20V 1.4A，青柠色。C2：0W，0V 0.0A，灰色。C3：33W，20V 1.4A，青柠色。A：0W，0V 0.0A，灰色。">
      <div class="pbr-ports">
        <div class="pbr-port is-on"><span class="pbr-port-name">C1</span><span class="pbr-port-band"><span class="pbr-pill">24<small>W</small></span><span class="pbr-pill">20<small>V</small>1.4<small>A</small></span></span></div>
        <div class="pbr-port is-off"><span class="pbr-port-name">C2</span><span class="pbr-port-band"><span class="pbr-pill">0<small>W</small></span><span class="pbr-pill">0<small>V</small>0.0<small>A</small></span></span></div>
        <div class="pbr-port is-on"><span class="pbr-port-name">C3</span><span class="pbr-port-band"><span class="pbr-pill">33<small>W</small></span><span class="pbr-pill">20<small>V</small>1.4<small>A</small></span></span></div>
        <div class="pbr-port is-off"><span class="pbr-port-name">A</span><span class="pbr-port-band"><span class="pbr-pill">0<small>W</small></span><span class="pbr-pill">0<small>V</small>0.0<small>A</small></span></span></div>
      </div>
    </div>
  </div>
  <figcaption>直通时的端口页面。C1 给 Mac 供电，C3 从充电器输入，C2 和 USB-A 口空闲。</figcaption>
</figure>

**100W。** 拔掉 C3 的输入、只用 C1 时，这个口跑满了 100W。这个数是我从充电宝屏幕上读的，没有在 Mac 上抓取。

所以想让 Mac 充得最快，就只插 C1。直通时最多 65W。这似乎很常见：一篇 [100W 充电宝汇总](https://mercury-pc.com/best-power-banks-with-100w-usb-c-output/) 发现，多数充电宝在直通时会掉到 30 到 65W。

## 直通是真正的旁路吗？

这一部分是和我一起排查的 AI 弄错了，而我弄对了。

充电宝做直通有两种方式。一种是把输入直接送到输出。另一种是让所有电都经过自己的电池，一边充一边放。如果整天插着，第二种会很快把电池用坏。

充电宝的统计页面上有两个计数器。`Accum.In` 是从外部进来的电量，`Accum.Out` 是从电池放出去的电量。

<figure class="pbr-figure">
  <div class="pbr-device">
    <div class="pbr-screen" role="img" aria-label="充电宝统计页面：Accum.In 573Wh，Accum.Out 319Wh，Cycles 3X，Temp 32°C 即 89°F。">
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
  <figcaption>统计页面：输入 573Wh，电池输出 319Wh，3 次循环，32°C。</figcaption>
</figure>

我一直插着用的这段时间里，`Accum.In` 从大约 300 到 400Wh 涨到了 570Wh。`Accum.Out` 一直停在大约 300 到 320Wh。

AI 一开始把 `Accum.Out` 当成所有端口的总输出，由此推出充电宝一直在消耗自己的电池再补回来。这是错的。`Accum.Out` 只统计从电池出去的电，而它几乎没动。

电池总共只有大约 90Wh（25,000mAh，按 3.6V 算）。它吸收不了这几百瓦时的差额。所以大部分电是从输入直接送到了我的设备，没有经过电池。这个直通是真正的旁路。

这也和充电宝自己的表现一致：它把自己充到 100% 就停下，然后继续直通供电。

## 一直插着对电池的代价

既然是真正的旁路，充电循环就不是问题。剩下的是日历老化：锂电池即使不用也会老化，满电和高温时老化得更快。

- **电量。** 满电时每节电芯大约 4.2V。这时电解液氧化和 SEI 膜增长都更快。
- **温度。** 经验上，温度每升高约 10°C，老化速度大约翻倍。

满电加高温是最糟的组合。插了 12 小时后，我的充电宝稳定在大约 32°C。这没问题，40°C 以上我才会开始担心。

所以真正的代价是电池长时间停在 100%。对一个兼当备用电池的桌面路由器来说，我能接受。我会留意它有没有鼓包。

还有另一个办法：用带定时的智能插座，让充电宝在 30% 到 90% 之间循环。对于没有真正旁路、会在顶部反复补电的充电宝，这明显比一直插着好。对这种有真正旁路的，就成了取舍：平均电量降下来了，但多了循环。

## 带充电上限的替代品

最干净的解决办法，是一个小巧、USB-C 输入、能设充电上限的充电宝。我找了一下。

- **EcoFlow RAPID Pro 20000mAh / 230W**（带一根内置 100W 线）。[用户手册](https://manuals.ecoflow.com/redirect?to=%2Fproduct%2Frapid-pro-power-bank-100w%3Flang%3Den_US)里写着，打开 Healthy Charging Mode（在设备设置或 App 里）后，可以设置充电上限和放电下限，并且支持直通。这是最接近需求的一款。手册没写能设置的范围。（[商店页面](https://us.ecoflow.com/collections/all-products-exclude-delta-3-series/products/ecoflow-rapid-pro-power-bank-20000mah-230w-100w-built-in-cable)，以及相关的 [RAPID Pro X](https://www.sunrun.com/products/ecoflow/rapidprox)。）27650mAh / 300W 那款我在资料里没找到同样的说明。
- **[Anker Prime 26K 300W](https://anker.ph/products/anker-prime-26250mah-300w-power-bank)。** App 能看电池健康，也能调每个口的输出。我没找到任何资料证明它有充电上限。一些导购文章提到的"80% Care Mode"在 Anker 自己的资料里找不到，"40 分钟充到 80%"说的是充电速度，不是上限。
- **[Anker SOLIX C300 DC](https://anker.com/uk/products/a17260z1)。** 一个更大的电源站，支持 140W USB-C 输入。规格写明不支持 UPS，而且有一篇[评测](https://the-gadgeteer.com/2024/11/26/anker-solix-c300-dc-portable-power-station-review/)专门抱怨它缺少 80% 上限。
- **改用磷酸铁锂（LiFePO4）**，比如 [Ionic GenBox 100](https://ionicbatteries.com/product/genbox-100-portable-power-bank/)：100W USB-C 输入输出，容量低于 100Wh。磷酸铁锂更耐得住长期满电。但它只有一根内置线，当不了多口路由器。

刚写这篇文章时，我的 HyperTower 就这样停在 100%，继续直通供电。试过 EcoFlow 后，我又回到了 SHARGE；下面的更新解释了原因。


## 2026 年 12 月 5 日：留下 SHARGE

[试过 EcoFlow RAPID Pro](/zh/posts/when-a-power-bank-becomes-a-software-product/) 后，我又用 SHARGE 跑了一次，**C3 接充电器，C2 接 Mac**。本文前面的观察用的是 C1 给 Mac 供电，端口配置不同。

下面是按顺序手动记下的读数，每条都标注了我发出该读数的时间（伦敦时间，即 GMT）。横线表示没有记录，不是零。Wh 两列是屏幕上的累计计数，不是每一行所代表阶段的用电量。

| 时间（GMT，伦敦时间） | 充电宝电量 | C3 输入（W） | C2 输出（W） | 累计输入（Wh） | 累计输出（Wh） | 充电宝温度（°C） | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 13:59 | 66% | 95+ | 33 | 639 | 371 | 19 | 屏幕显示 Passthrough |
| 14:00 | 68% | — | 约 30，短暂为 20 | — | — | 20 | |
| 14:10 | 78% | 80–85 | 20–30 | 653 | 371 | 26 | |
| 14:33 | 90% | 42–50 | 20–30 | 670 | 371 | 31 | |
| 15:13 | 93% | 20–25 | 20–40 | 677 | 372 | 31 | 拔掉输入之前 |
| 15:36 | 78% | 已断开 | 20–30 | 677 | 384 | 30 | 最后一次读数 |

输入接着时，充电宝一边给 Mac 供电，一边从 66% 充到 93%。累计输入增加了 **38 Wh**，累计输出只增加了 **1 Wh**。拔掉输入后，电量从 93% 降到 78%；累计输入不变（**+0 Wh**），累计输出增加了 **12 Wh**。这个区别值得留意。

我还在 iStat 的适配器功率栏里看到过 50–60 W。拔掉充电输入后，iStat 显示可用的适配器功率为 100 W，这时充电宝正在给 Mac 供电。这是 Mac 可用的适配器容量，不是 C2 口实际的取电功率。上表的 C2 数字才是我从充电宝上看到的实际输出读数。

在和 EcoFlow 相似的桌面使用条件下，就充电和供电而言，SHARGE 给我的感觉扎实得多。直通用起来让人放心，温度也令人满意：首次读数为 19°C，记录到的最高温度为 31°C。

**我会留下 SHARGE，把 EcoFlow 退掉。** 我仍然喜欢 EcoFlow 的 BLE 访问、数据监测和健康充电上下限，也希望 SHARGE 有这些功能。不过，对我来说，充电体验更重要，SHARGE 才是我想继续用的那一个。

## 2026 年 12 月 26 日：它自己会停在 100% 之前

又用了一段时间，有件事我已经见过两次：充电器接着、充电宝同时给笔记本充电时，它没有把自己充到 100%，而是停在 80% 或 90% 左右，屏幕上显示直通。这和我刚写这篇时不一样，那时它会把自己充满到 100%。它也没有过热，大约 35 到 36°C。

所以，虽然没有相关设置，它里面似乎内置了一些聪明的逻辑。我查了 SHARGE 有没有写过这一点。[产品页](https://sharge.com/products/hypertower-170w-power-bank)的 FAQ 只说明了什么时候允许直通：电量要高于 50%，输入要不低于 65W。关于停在 80% 或 90%，一个字都没提。[用户手册页面](https://sharge.com/pages/user-manual)上没有这款的手册，我也没找到有评测提到同样的现象。所以这是我在自己桌上看到的情况，不是官方写明的功能。

它不告诉你这一点，有点奇怪。但一个能给桌面分配电力、温度不高、又不会整天停在 100% 的充电宝，正是我一直在找的那一个。这次买得我真的很满意。😊
