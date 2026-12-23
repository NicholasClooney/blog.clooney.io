# EDControlRoom

- 层级：旗舰
- 一句话：给《Elite Dangerous》商人和运货玩家的控制室，局域网里任何设备都能打开。
- 仓库：https://github.com/TheClooneyCollection/EDControlRoom
- 建仓：2026-05-27；最后提交：2026-12-23；star：2（2026-12-23）
- 语言：Python 3.12+；许可证：MIT
- 版本 / 发布：有带版本号的 release（README 有 release 徽章；release 页今天被限流没读到，待补）。
- 现在的博客 Projects 页：在，但文字写的是早期的“commander-assist / 计算机视觉自动化”，README 现在主打行情、航线和 Hub，两边对不上。

## 它做什么

本地自建 EDDN 行情库（1 万多个市场约 40 MB），按每小时利润排往返航线，比较任意两个市场的最佳买卖，内置 Inara 搜索，多台机器汇总到一个 Hub，运货历史统计，语音播报（Piper 或系统语音），支持 Steam Deck；另有可选的辅助运货循环（README 里有服务条款风险提示）。

## 技术栈

- Python 3.12+
- 局域网 Web 前端
- EDDN 实时数据
- 本地 EDDN 行情库
- Piper TTS
- macOS / Windows / Linux / Steam Deck

## 吸引人的点

- Markets、Routes、Inara 搜索、Two-way haul 四张截图现成
- 有 Discord 和 YouTube 直播演示
- 可以在 Vision Pro 里边玩边看（和 VR 文章互相引流）
- 12月23日还在更新，是今年持续最久的项目之一

## 截图和素材

- repo: docs/assets/screenshots/intro-markets.png
- repo: docs/assets/screenshots/intro-routes.png
- repo: docs/assets/screenshots/intro-inara-search.png
- repo: docs/assets/screenshots/intro-two-way-haul.png
- repo: docs/assets/screenshots/eddn-routes.png, markets-best-deal.png, quick-controls.png, two-way-haul.png
- repo: docs/assets/haul-vr.png, docs/assets/spansh-routes.png
- repo: assets/logos/hyperspace-trail-wordmark-light.png / -dark.png（logo）
- blog: /assets/images/projects/EDControlRoom.png

## 可以引流的博客内容

- 2026-11-14 [Vision Pro MVD / ALVR Best Practices - No More Stuttering!](https://blog.clooney.io/posts/vision-pro-mvd-alvr-stutter-awdl-channel-hopping/)
- 时间线：时间线 2026-11-11 有一条 Thoughts：/timeline/2026-11-11-thinking-edcontrolroom/

## 备注

README 写明项目源自 SKai2 的 ED autopilot，展示时保留这句来源说明。
