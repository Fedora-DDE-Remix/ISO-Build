# Fedora DDE Remix 45.20261201 验证记录

## Fedora Workstation 原版流程

从 Fedora 官方下载 Fedora Workstation 45 x86_64 原版
`Fedora-Workstation-Live-45-1.4.x86_64.iso`，核对 SHA-256
`68338c6bfe4f0d64151f2e47efe9f44a8855ad05b460e56b844fb3fa2c9a3beb` 后用 KVM 启动。
默认启动项完成介质自检后自动进入 Live 会话，欢迎页显示 **Install Fedora Linux…**
和 **Not Now**。分别实测，安装按钮进入 Anaconda 的语言页，暂不安装回到桌面。
[官方 Workstation ISO 下载和校验值](https://fedoraproject.org/workstation/download/)。

## Remix 镜像身份

| 项目 | 值 |
| --- | --- |
| 配方提交 | `0ee39147bf65e811315e6ff4ed77d3cdd4bb98c6` |
| 安装器 | `fedora-dde-installer-0.3.0-0.4.fc45.x86_64` |
| ISO | `Fedora-DDE-Remix-45.20261201-x86_64.iso` |
| ISO 大小 | 3,539,834,880 字节 |
| ISO SHA-256 | `b91df8e4673d96749d5bb19ca16b6f59162e2e45dd128c09e8c0b740886d30cf` |
| Actions ZIP SHA-256 | `7cf157a178d3719d821816f6f9f595b63e859fd7e04db1274635fe48693ce53c` |

正式 COPR 的 `dde-desktop-comps-6.2.1-7.fc45.noarch` 与 `dde-desktop` 组继续提供
桌面包，构建核对组的 73 个必装包。镜像检查验证自检引导、欢迎页和 Live 设置模板。
Actions ZIP 和解包后的 ISO 均已在宿主机核对 SHA-256。
[构建和安装测试](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464) ·
[ISO 下载](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15409388816)。

## 本机 KVM

QEMU 8.2.10、OVMF、4 vCPU 和 8 GiB 内存。第一次从默认介质自检项启动，观察到
自动登录和欢迎页。点 **Not Now** 到达可用桌面，再点桌面安装图标直接到安装器
语言选择页。第二次从普通 `Start` 启动项进入欢迎页，点 **Install Fedora DDE Remix…**
直接进入同一个语言选择页。两条图形入口均可直接打开安装器。

在第二次启动中对 16,000,000,000 字节的 VirtIO 虚拟盘执行 LUKS2/Btrfs 全盘
安装。在同一 Live 会话保存账户、简体中文、键盘和 Shanghai 时区，达到配置
进度 100%。用安装器的重启按钮结束 Live 后，确认虚拟光驱为空并从硬盘启动。
解锁后出现新账户的 DDM 密码登录页，登录后可以打开文件管理器，SELinux 为
Enforcing，根与 home 挂载在 LUKS2 内部的 Btrfs。三个本机虚拟机阶段均正常
退出，随后再次核对 ISO 的 SHA-256。


## CI 安装矩阵

九组使用同一份 ISO 和 KVM，各配 4 vCPU、8 GiB 内存。每组在 Live 检查
`ddm-autologin` 创建的 Wayland 会话与实际欢迎页画面。安装后拔掉 ISO，
硬盘启动通过 `ddm` 完成一次真实密码登录，确认临时账户和自动登录配置只在 Live 生效，
Live 和硬盘系统均为 SELinux Enforcing。

| 分区与引导场景 | 结果 |
| --- | --- |
| UEFI / GPT / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15412946721) |
| BIOS / GPT / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15410984997) |
| BIOS / MBR / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15413410363) |
| UEFI / XFS 根、独立 ext4 home 和 swap | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15413330380) |
| UEFI / 保留 ESP 和 ext4 home | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15411079206) |
| UEFI / 16 GB / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15413020766) |
| UEFI / 16 GB / LUKS2 / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15412450201) |
| BIOS / GPT / LUKS2 / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15413351980) |
| UEFI / LUKS2 / XFS | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46481703464/artifacts/15412933207) |


九份报告均核对 ISO SHA-256、Live 与硬盘 boot ID、真实桌面会话和 COPR 包来源。
安装阶段使用独立挂载命名空间，收尾后挂载与加密映射的所有权清单为空。三个
加密场景从 initramfs 实际解锁，保留分区场景核对 ESP 和 home 的身份及文件内容。
16 GB 加密场景从原始自检项启动并复核实际挂载介质返回码。
[证据 ZIP 和报告的 SHA-256](validation/45.20261201-results.json)。
