---
title: "当充电宝成为软件产品"
date: 2026-12-04
time: "00:33"
tags:
  - hardware
  - usb-c
excerpt: |
  我为了充电上限买了 EcoFlow RAPID Pro，结果开始调试阈值、观察输入消失，最后只希望 SHARGE 能多一个设置。
---

在[上一篇文章](/zh/posts/a-power-bank-as-a-desk-power-router/)里，我把 SHARGE HyperTower 170W 接在墙上充电器和桌面设备之间。接下来想要的功能很简单：让它一直插着电，却不用让自身电池始终保持 100%。

我在 Amazon UK 花 £47.50 买了 EcoFlow RAPID Pro 20,000mAh / 230W。充电上限、App、逐端口读数，还有固件更新，听起来正是我想要的升级。然后，我开始调试一个充电宝。

这是从 2026 年 12 月 3 日开始，对一台设备的早期观察。下文所述更新后的固件版本为 6.1.0.1。原始数据来自设备及其 App，没有经过独立 USB 功率计验证。下方注明日期的 BLE 后续记录补充了一段短时采样，以及后来单独观察到的充电器屏幕读数。上报的荷电状态（SOC）是估计值，并不是对实际储存能量的测量。

[[toc]]

<style>
.rapid-evidence { margin: 1.5rem 0; }
.rapid-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
.rapid-evidence a { display: block; }
.rapid-evidence img { display: block; width: 100%; max-width: 22rem; height: auto; margin: auto; border-radius: .6rem; }
.rapid-evidence figcaption { text-align: center; font-size: .9em; margin-top: .8rem; }
@media (max-width: 540px) { .rapid-pair { grid-template-columns: 1fr; } }
</style>

## 我只是想要一个 80% 上限

SHARGE 已经满足了我在桌面上的许多需求。我没找到的，是让它在充满之前就停止给自身电池充电的设置。

在 EcoFlow 上，我开启电池健康管理，把放电下限设为 20%，充电上限设为 80%。App 说，电量达到这些阈值时就会停止充电或放电。我还没测试放电下限是否实际生效。充电上限则无法设到 80% 以下，所以放在桌面上维持 50–60% 电量并不是一个可选方案。

App 很吸引人。它显示每个 USB-C 端口的输入输出功率、电压和电流，有时还把电量显示到小数点后两位。我能看着充电器、充电宝和笔记本如何配合，不用只对着一个充电图标猜。

## 然后，上限不管用了

80% 上限最初是有效的。更新到固件 6.1.0.1 后，我看到电池超过上限仍在继续充电。

最开始，屏幕显示 80.01%，输入 31.6W、输出 30.3W。单看这一组数据并不让人担心：输入可能是在给连接的设备供电，差额用于转换损耗和充电宝自身的电子元件。

随后我断开输出。App 显示电量 80.86%，输入 25.7W，没有输出。之后显示电量超过了 81%。App 和设备本身仍然都显示充电上限设为 80%。

<figure class="rapid-evidence">
<div class="rapid-pair">
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/charge-limits.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/charge-limits.jpg" alt="电池健康管理已开启，放电下限 20%，充电上限 80%。" width="591" height="1280" loading="lazy"></a>
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/charging-above-limit.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/charging-above-limit.jpg" alt="电量 80.86%，输入 25.7W，输出 0W。" width="591" height="1280" loading="lazy"></a>
</div>
<figcaption>设置好的上限，以及随后超过上限的读数。没有连接输出设备时，输入功率就无法简单解释为在给笔记本供电。</figcaption>
</figure>

我先让它放电到约 79%，重新连接充电器，再让它充回 80%。这一次，输入按预期停止了。

这很像一种状态机问题：跨过一次阈值，让内部状态重新回到正确的位置。但这只是猜想，并非诊断。我不知道它的实现方式，一次恢复也不足以证明这是可靠的解决办法，或确认这个固件版本存在回归问题。

## 它正常工作过，但没有一直如此

恢复后，我观察到约 56W 输入、52W 输出给笔记本，在那段观察期间，显示电量保持在 80.01%。这看起来正是我想要的行为：给桌面供电，同时让充电宝停在上限附近。但百分比稳定本身不能证明储存的能量也稳定。

事情没有一直这么简单。充电器仍然连接着时，我后来看到显示电量降到 78–79%，再回升到 80%。有时 App 显示完全没有输入，但输出仍在继续，看起来像是电池接管了供电。

<figure class="rapid-evidence">
<div class="rapid-pair">
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/input-stopped.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/input-stopped.jpg" alt="23:11：79%，正在放电，输入 0W、输出 15.3W；C1 显示 5.1V、3.0A。" width="591" height="1280" loading="lazy"></a>
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/input-resumed.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/input-resumed.jpg" alt="23:14：79.01%，正在充电，输入 32.4W、输出 15.3W；C1 仍显示 5.1V、3.0A。" width="591" height="1280" loading="lazy"></a>
</div>
<figcaption>相隔三分钟的两张截图：输入先显示为零，随后为 32.4W，输出都为 15.3W。我是在外部电源连接着的情况下观察到这种现象的；这两张截图并不是期间所有变化的连续记录。</figcaption>
</figure>

功率读数也让人困惑。使用我辨认为 95W 的充电器直连笔记本时，我观察到约 94W。经过 EcoFlow 时，却也出现过上图中低得多的组合：32.4W 输入、15.3W 输出。这不是在相同笔记本电量、负载和温度下进行的受控对照，所以不能据此认定存在一个固定的输出上限。

截图里还有一个值得追查的细节：两张低输出截图中的 C1 都显示 5.1V、3.0A。而较早那张输出 30.3W 的截图显示的是 20.2V、1.5A。变化的不只是功率，显示的输出电压也变了。下一步测试之一，就是同时记录这些读数和 Mac 的 USB-PD 协商信息。

我还无法判断输入中断是充电策略、温度、协商，还是固件问题造成的。输入与输出之间的差额，也不能直接告诉我究竟有多少功率进入电池。

## 读数更多，问题也更多

界面提供的信息足以让我注意到这些变化，却不足以解释它们。

在另一次边充边放测试中，我拔掉笔记本后，充电宝在 80.01% 电量时短暂显示约 94W 输入，随后稳定下来并停止充电。我无法分辨那是真实的瞬间变化，还是不同读数的更新时间不一致。同样，电量停在设置的上限附近、笔记本正在获得供电时，界面仍显示“Charging”和剩余充电时间，也让人困惑。

我希望它能区分给电池充电和给外部设备供电，并显示电池自身的净充放电功率。这比电量百分比多显示一位小数更有用。

<details>
<summary>调查中的另外两组读数</summary>

<figure class="rapid-evidence">
<div class="rapid-pair">
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/96w-input.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/96w-input.jpg" alt="电量 26.27%，输入 96W，没有输出；C2 显示 19.2V、5.0A。" width="591" height="1280" loading="lazy"></a>
<a href="/assets/images/when-a-power-bank-becomes-a-software-product/80-percent-pass-through.jpg"><img src="/assets/images/when-a-power-bank-becomes-a-software-product/80-percent-pass-through.jpg" alt="电量 80.01%，输入 31.6W、输出 30.3W，并显示 Charging。" width="591" height="1280" loading="lazy"></a>
</div>
<figcaption>在较早的一次充电测试中，App 确实报告过 96W 输入。另一张显示在 80.01% 时同时输入和输出，但单张截图无法证明这种状态持续了多久。</figcaption>
</figure>

</details>

电量百分比稳定，也不能证明电池在电气上被旁路。它告诉我的是某段观察期间显示的电量，并不能排除内部存在小幅充放电循环。

这个谨慎程度也应该适用于我上一篇 SHARGE 文章。当时，我根据能量计数器以及对其统计含义的理解，称它是真正的旁路。我并没有独立验证它的内部供电路径。这里比较的是我在桌面上感受到的行为，并不是宣称已经确认了两台设备的电路设计。

## 2026 年 12 月 4 日：BLE 后续记录

我用同一版本固件记录了不到五分钟的数据，充电上限仍为 80%，C2 接外部输入，内置 C1 线给 MacBook Pro 供电。输入反复停止、恢复，而每组采样里都还有输出。

我按同一个 BLE 帧序号对齐 SOC、功率和电池状态：292.465 秒内共得到 290 组完整数据，没有对缺失字段插值。完整数据组之间的最大间隔为 1.237 秒。这些是解码后的设备上报值，并非经过校准的外部测量；这种记录格式也无法排除更底层的丢包或解析失败。

下表时间均为 UTC。每个区间结束于下一状态的首个采样，或整段记录的最后一个采样。状态切换的时间分辨率约为一秒；首尾两个区间都只是部分周期。

| 区间（UTC） | 时长 | 上报状态 | 输入 | 输出 | 上报 SOC |
| --- | ---: | --- | ---: | ---: | --- |
| 17:03:45.395–17:04:35.643 | 50.248 s | 1 / Discharging | 0 W | 14.0–50.2 W | 79.999% |
| 17:04:35.643–17:06:12.433 | 96.790 s | 2 / Charging | 1.0–94.5 W | 2.0–56.2 W | 80.019% |
| 17:06:12.433–17:08:01.857 | 109.424 s | 1 / Discharging | 0 W | 12.0–44.2 W | 80.009% → 79.999% |
| 17:08:01.857–17:08:37.860 | 36.003 s | 2 / Charging | 1.0–56.8 W | 12.1–46.2 W | 80.009–80.019% |

“Charging”和“Discharging”是根据这台设备的行为推断的标签，并非已核实的官方状态定义。159 组零输入数据全部为状态 1，131 组正输入数据全部为状态 2。C1 始终为 20.1–20.2 V，持续向外供电；协议功率字段用负号表示输出。零输入区间内，C2 的电压、电流和功率字段缺失。字段缺失并不等于独立测得电压为零。C3/C4 也未出现，充电上限字段全程保持为 80。

较长的零输入区间最能说明问题。将每个采样的输出功率保持到下一个采样，包括输入恢复前的最后一段间隔，得到 **109.424 秒内输出 0.861435 Wh**，时间加权平均功率为 **28.341 W**（经四舍五入）。以[官方标称容量 72 Wh](https://us.ecoflow.com/products/ecoflow-rapid-pro-power-bank-20000mah-230w-100w-built-in-cable) 为基准，这约相当于标称能量容量的 **1.196 个百分点**。但上报 SOC 只从 **80.009% 降到 79.999%**，下降了 **0.010 个百分点**。

如果这些输出全部来自电池，那么尚未计入转换损耗，就已经消耗了约 1.2 个百分点的标称能量容量。标称容量不是实测可用容量，SOC 也不必与能量百分比完全一致。这只是近似的一致性核对，并非经过校准的容量测试。用梯形积分计算得到 0.858746 Wh，因此这两种积分方法的选择解释不了差异。零输入区间的输出也不等于整段记录的电池净消耗，因为中间恢复的输入可以补充能量。

分析完这段记录后，我在**后来另一次独立观察**中看到：上限仍为 80%，我的 BLE 界面显示 Discharging 时，充电器自身的屏幕也显示 0 W。这为输入确实停止提供了支持，但仍受充电器显示分辨率和精度限制。我没有记录精确时间戳，也没有同步的外部功率计曲线，所以它不是对上面那段 109 秒区间的外部测量。

如果输入确实停止，而且没有其他外部电源，那么持续输出就必须从电池取能。BLE SOC 的变化远小于记录中的输出所对应的能量；它在这里未能合理跟踪短时消耗，也不能证明实际储存的能量一直保持在 80%。

我仍然不知道输入为何停止、SOC 如何计算，以及内部供电路径如何安排。SOC 延迟或滤波、接近上限时的特殊行为，或对解码字段的理解不完整，都仍有可能。这不能证明百分比造假、固件缺陷或电池在电气上被旁路；我没有测量电芯侧功率。[EcoFlow 官方 FAQ](https://www.ecoflow.com/us/support/faq?category=ecoflow-rapid-pro-power-bank-20-000mah-230w-100w-built-in-cable) 说明支持边充边放，要求充电器额定功率至少为 20 W，且输入大于输出以保障满负载运行。我不认为这等于承诺在设定上限处输入永不中断，或电芯完全不发生充放电循环。

下一步对照是：SOC 仍接近 80% 时，把上限提高到 90%，保持相同电源和负载，观察输入是否还会反复停止、恢复。**这项对照尚未进行。** 它可以检验这种行为是否与上限有关，但不能单独解决 SOC 准确性问题，也不能证明存在硬件旁路。

## 我还是想要那个设置

我买 EcoFlow，是因为它的软件给了我更多控制。但到目前为止，在我的桌面使用场景里，SHARGE 反而让我觉得更可靠。如果它有充电保护设置，我大概就会继续用它。

EcoFlow 曾在设定的上限处停止充电，我也见过它在给笔记本供电的同时显示约 80% 电量。我同样见过显示电量超过上限，以及输入消失而输出继续。后续记录让我更难把百分比稳定当作实际储存能量稳定的证据。接下来，我想连续记录几个小时的运行情况，重复阈值测试，并在相近条件下比较直连充电和经过 EcoFlow 的表现。独立的输入、输出功率计能帮助区分真实功率变化和 App 遥测显示。

花 £47.50 买到这些功能，有不少东西值得探索。但我原本想要的是一个可以放心放在桌面上的设备。当充电宝开始拥有设置和固件更新，把这些行为做好，就和接口、电池一样成了产品的一部分。
