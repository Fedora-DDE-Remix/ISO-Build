# Fedora DDE Remix 45.20261201.1 Plymouth 验证记录

| 项目 | 值 |
| --- | --- |
| 配方提交 | `eaedb6e59b5c12f0be316f4e5ee11f95b2fa6a54` |
| 镜像 | `Fedora-DDE-Remix-45.20261201.1-x86_64.iso` |
| ISO 大小 | 3,541,798,912 字节 |
| ISO SHA-256 | `96f5812da691638a247d203c647c99dce4af767173864da1c96aeb064b80f36d` |
| Actions ZIP SHA-256 | `a8f238d7838de3197d0094413fc41394de66dff5f4546cbc326ce08cee562868` |

在宿主机核对下载的 Actions ZIP 及解包后 ISO 的 SHA-256。镜像的 BIOS 和
UEFI 普通、自检入口均包含 `quiet rhgb`，内嵌介质校验值有效。
[构建与安装测试](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587) ·
[镜像下载](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15441543552)。

## Fedora 原版对照

对照镜像为 `Fedora-Workstation-Live-45-1.4.x86_64.iso`，SHA-256 为
`68338c6bfe4f0d64151f2e47efe9f44a8855ad05b460e56b844fb3fa2c9a3beb`。
逐一提取两份 ISO 的 initrd 内容并核对 SHA-256。66 个动画帧、BGRT 与 Spinner
主题配置和 `two-step.so` 图形插件逐字节一致。Remix 水印来自
`fedora-remix-logos` 中的透明蓝色标识，由配置 RPM 按原字节安装和打入 initrd。
[官方 Workstation 镜像](https://fedoraproject.org/workstation/download/)。

## 本机 KVM

使用 QEMU 8.2.10、4 vCPU、8 GiB 内存。SeaBIOS 从普通启动项显示黑底转圈和
Remix 标识，随后进入 Live 欢迎页。OVMF 从默认介质自检项显示 TianoCore
固件标志、转圈和 Remix 标识，完成自检后也进入 Live 欢迎页。两次均保存了多个
可见水印且转圈位置不同的实际帧。

从 OVMF Live 欢迎页完成 16,000,000,000 字节虚拟盘上的 LUKS2/Btrfs 图形安装，
并在同一 Live 会话配置账户。移除 ISO 后从硬盘启动，Plymouth 显示图形口令框。
实测拒绝一次错误口令，正确口令解锁后再显示固件标志和转圈，直到 DDM 登录页。
新账户可登录 DDE 并打开文件管理器。终端确认硬盘内核命令行实际含
`rhgb quiet`，当前主题为 `bgrt`，SELinux 为 Enforcing。
三个虚拟机阶段正常退出，随后再次核对 ISO SHA-256。


## CI 安装矩阵

九组均使用同一份 ISO 和 KVM，各配 4 vCPU、8 GiB 内存。每组验证 Live 的图形启动
参数、BGRT 主题和原始 Remix 水印，并检查硬盘重建的 initrd 包含图形插件、
Spinner 动画帧及同一份水印。各组均完成安装、拔除 ISO 后的硬盘启动和 DDM 登录，
Live 和安装后均为 SELinux Enforcing。

| 分区和引导场景 | 结果 |
| --- | --- |
| UEFI / GPT / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15443668396) |
| BIOS / GPT / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15444625501) |
| BIOS / MBR / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15443918767) |
| UEFI / XFS 根、独立 ext4 home 和 swap | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15443248705) |
| UEFI / 保留 ESP 和 ext4 home | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15444087583) |
| UEFI / 16 GB / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15443803410) |
| UEFI / 16 GB / LUKS2 / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15442089507) |
| BIOS / GPT / LUKS2 / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15444199047) |
| UEFI / LUKS2 / XFS | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46549434587/artifacts/15445945061) |


核对九份证据的 ZIP 和报告 SHA-256，验证镜像身份、Live 与硬盘的 boot ID、
安装挂载命名空间和最终清理状态。三个加密场景均从 initramfs 解锁。
[证据 ZIP 和报告的 SHA-256](validation/45.20261201.1-results.json)。
