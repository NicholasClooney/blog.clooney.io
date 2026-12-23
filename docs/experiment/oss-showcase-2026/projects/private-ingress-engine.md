# Private Ingress Engine Template

- 层级：扎实
- 一句话：完全私有的自托管入口：在 tailnet 上用自己的域名和子域名暴露服务，公网看不见。
- 仓库：https://github.com/TheClooneyCollection/private-ingress-engine-template
- 建仓：2026-02-13；最后提交：2026-05-28；star：0（2026-12-23）
- 语言：Docker / Caddy 配置；许可证：仓库里没检测到许可证
- 版本 / 发布：无。
- 现在的博客 Projects 页：在；标签写的是 Nginx，README 写的是 Caddy，两边不一致。

## 它做什么

Tailscale 容器加入 tailnet，Caddy 共享它的网络并用 DNS-01 签证书做反向代理，只放行来自 tailnet 或本机的请求。

## 技术栈

- Docker
- Tailscale
- Caddy
- ACME DNS-01
- DNS 重写（NextDNS 等）
- 1Password

## 吸引人的点

- “到处能访问、公网上隐形”这句话本身就是卖点
- 有架构图

## 截图和素材

- repo: docs/private-ingress-architecture.svg
- blog: /assets/images/projects/private-ingress-engine-diagram.png

## 可以引流的博客内容

- 2026-02-08 [A Private Ingress Engine That’s Everywhere-Accessible but Publicly Invisible](https://blog.clooney.io/posts/a-everywhere-accessible-but-publicly-invisible-ingress-engine/)
