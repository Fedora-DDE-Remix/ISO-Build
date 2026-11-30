# Fedora DDE Remix 45.20261130 验证记录

| 项目 | 值 |
| --- | --- |
| 系统 | Fedora 45，x86_64，传统可写 RPM / DNF 系统 |
| 配方提交 | `a0da557f043e7d6e1d03feb1a0b42d8e0b2c0d1d` |
| 安装器 | `fedora-dde-installer-0.3.0-0.4.fc45.x86_64`，源码 `8c1c9337d164fce89a77c5802d49a149a4dc2c4a` |
| ISO | `Fedora-DDE-Remix-45.20261130-x86_64.iso` |
| ISO 大小 | 3,539,830,784 字节 |
| ISO SHA-256 | `3b0d8323f084dcd2a74d621e34cabf5d0ce9b40281fe67f6866f05909c3cdf8a` |
| Actions ZIP SHA-256 | `f34685a9e4f4166c3e03d5b3e2dade13ac9166d5f5bad272ebe281a653300deb` |

本机下载后分别核验 Actions ZIP 和解包后的 ISO。完成虚拟机测试后再次核验 ISO SHA-256。
[构建和安装测试](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665) ·
[ISO 下载](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15378154723)。

## DDE 软件组

先安装签名已核验的 `dde-desktop-comps-6.2.1-7.fc45.noarch`，再用
`dnf group install dde-desktop` 安装桌面。组的 73 个必装包全部安装，
其中包含 Discover、Flatpak 和 PackageKit 插件及 DDE Portal。文件管理器、
桌面基础包和 schemas 使用正式 COPR RPM。构建通过 SELinux 标签、Fedora PAM、
schemas 严格编译、默认壁纸与 Remix 标识、两种固件引导和介质自检文件检查。
[正式 COPR 软件组构建](https://copr.fedorainfracloud.org/coprs/mozixun/Fedora-DDE-Remix/build/11409359/) ·
[ISO compose 日志](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/job/141844187704)。

| 软件 | 镜像版本 | DNF 来源 |
| --- | --- | --- |
| DDM | `0.5.0-9.fc45` | 正式 COPR |
| DDE Shell | `6.2.1-5.fc45` | 正式 COPR |
| DDE Services | `6.2.2-0.3.20261120gitf22b96b.fc45` | 正式 COPR |
| Treeland | `0.12.1-2.20261130git5486f6b.fc45` | 正式 COPR |
| 文件管理器桌面组件 | `6.6.7-10.fc45` | 正式 COPR |
| 桌面基础包 | `2026.10.28-2.fc45` | 正式 COPR |
| 桌面 schemas | `6.0.13-2.fc45` | 正式 COPR |
| DDE Portal | `1.1.12-1.20261126git37173fa.fc45` | 正式 COPR |
| Discover 及两个插件 | `6.8.3-1.fc45` | Fedora Updates |

## 本机 KVM 图形验证

使用 QEMU 8.2.10、OVMF、KVM、4 vCPU、8 GiB 内存和一块 16,000,000,000 字节
的 VirtIO 盘。从默认自检项进入 DDM，用 Live 账户登录，通过桌面快捷方式和
Polkit 认证进入安装器。选用全盘 LUKS2/Btrfs，随后在同一 Live 会话设置账户、
简体中文、键盘和 Shanghai 时区，直到配置进度 100%。

点选安装器的重启按钮。QEMU 正常退出后，使用同一个硬盘且光驱为空的配置启动，
实际输入一次错误的口令并验证拒绝，再用正确口令解锁。登录新账户后核对
SELinux 为 Enforcing，LUKS 头版本为 2，`/` 和 `/home` 在同一加密 Btrfs 上，
zram 仍为 swap。

文件管理器可打开并加载磁盘列表。Discover 可加载首页、已安装的软件和更新页面，
PackageKit 的 `get-updates` 事务成功，Flatpak 后端也可读取 Fedora 软件目录。
从图形会话发出标准 FileChooser D-Bus 请求，观察到 DDE 后端接收请求，实际点选
测试文件后收到成功响应与正确 URI。本次硬盘启动的 systemd-coredump 日志为空，
虚拟机正常关机。


## CI 安装矩阵

九组均使用同一份 ISO、KVM、4 vCPU 和 8 GiB 内存。每组完成安装、拔掉 ISO 后的
硬盘启动及实际 DDM 登录，Live 和安装后均为 SELinux Enforcing。三组 LUKS2
均从 initramfs 口令提示解锁，保留分区场景核对 ESP、home 和样本内容。16 GB
加密场景从默认介质自检项启动，并现场核验挂载介质的校验返回码。

| 分区与引导场景 | 结果 |
| --- | --- |
| UEFI / GPT / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15381480854) |
| BIOS / GPT / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15380094658) |
| BIOS / MBR / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15380422838) |
| UEFI / XFS 根、独立 ext4 home 和 swap | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15381931040) |
| UEFI / 保留 ESP 和 ext4 home | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15381761153) |
| UEFI / 16 GB / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15381271376) |
| UEFI / 16 GB / LUKS2 / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15379049686) |
| BIOS / GPT / LUKS2 / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15380604749) |
| UEFI / LUKS2 / XFS | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46417603665/artifacts/15384205419) |


九份证据 ZIP 均已下载并核对大小、SHA-256、镜像来源、Live 与硬盘的 boot ID
和实际核心桌面 RPM 来源。各报告确认七个安装阶段在同一隔离挂载命名空间执行，
收尾后的挂载和 mapper 所有权清单为空。
[证据和报告的 SHA-256](validation/45.20261130-results.json)。
