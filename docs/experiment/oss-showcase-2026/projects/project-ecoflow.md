# EcoFlow BLE Board (project-ecoflow)

- 层级：扎实
- 一句话：在 Mac 上实时看 EcoFlow RAPID Pro 充电宝：电量、温度、每个 USB-C 口的功率。
- 仓库：https://github.com/NicholasClooney/project-ecoflow
- 建仓：2026-12-04；最后提交：2026-12-05；star：0（2026-12-23）
- 语言：Python 3.13+；许可证：仓库里没检测到许可证
- 版本 / 发布：无。
- 现在的博客 Projects 页：不在。

## 它做什么

终端看板和网页看板共用一个 BLE 连接；可以本地录制遥测数据，用来排查输入中断和输出电压变化；带 GATT 检查和协议取证文档。

## 技术栈

- Python 3.13+
- uv
- Bluetooth LE / GATT
- macOS Keychain
- 终端 TUI + Web 看板

## 吸引人的点

- 两篇配套文章已经写好，引流最顺
- 两张真机截图（网页版和终端版）
- “充电宝变成软件产品”的角度很抓人

## 截图和素材

- repo: docs/images/web-board.png（1712×1596，可直接取）
- repo: docs/images/terminal-board.png（1190×578，可直接取）

## 可以引流的博客内容

- 2026-12-04 [When a Power Bank Becomes a Software Product](https://blog.clooney.io/posts/when-a-power-bank-becomes-a-software-product/)
- 2026-12-03 [A Power Bank as a Desk Power Router](https://blog.clooney.io/posts/a-power-bank-as-a-desk-power-router/)

## 备注

没有 LICENSE 文件的话严格说不算开源，建议补一个。
