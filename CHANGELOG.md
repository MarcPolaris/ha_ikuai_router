# 更新日志

版本号与 `manifest.json` 中的 `version` 一致，对应 git tag `v1.1.0`。

## 1.1.0 — 2026-12-05

### 新增
- **总览传感器** `sensor.*_overview`：把关键状态聚合成一个实体，方便在仪表盘一屏查看。
- **按 MAC 封禁 / 解封按钮**：配合新增的 MAC 输入框，输入终端 MAC 后一键封禁或解除。
- **远程唤醒（Wake-on-LAN）**：新增 `wake` 按钮和 `ikuai_router.wake_device` 服务，向指定 MAC 发本地 UDP 魔术包，不依赖路由器接口。
- **每接口 IPv4 地址与 WAN 连接时长传感器**：补上 WAN 口实际 IP 和本次连接持续时间。

### 改进
- **设备名与配置条目标题跟随固件版本**：升级固件后主设备、子设备以及 Companion App「中枢」分组里的标题都自动刷新，不再停在旧版本号。
- 品牌图标换成用户提供的爱快官方标识（`Ikuai_A`，1024px 源图）。

## 1.0.0 — 2026-11-05

### 新增
- iKuai Router 集成首个版本，合并 `PraxiGEN/ha_ikuai_connect` 与 `dscao/ikuai` 的能力，走爱快 OpenAPI v4（HTTPS + Bearer 令牌）。
- 实体覆盖网口状态、在线终端、备份状态、流量统计与系统信息；支持配置流程、HACS 安装与中英双语文档。
