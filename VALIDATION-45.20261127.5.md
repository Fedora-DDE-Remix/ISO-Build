# Fedora DDE Remix 45.20261127.5 验证记录

## 镜像身份

| 项目 | 值 |
| --- | --- |
| 系统 | Fedora 45 / x86_64，传统可写 RPM / DNF 系统 |
| 配方提交 | `41766497dd51197fa1106cde77975431935345f5` |
| 安装器源码 | `8c1c9337d164fce89a77c5802d49a149a4dc2c4a` |
| 镜像内安装器 | 从该源码构建的 `fedora-dde-installer-0.3.0-0.4.fc45.x86_64` |
| ISO | `Fedora-DDE-Remix-45.20261127.5-x86_64.iso` |
| ISO 字节数 | `3462653952` |
| ISO SHA-256 | `b7c161a3d393fdf0e529603612e8c78f5cb7cf0c79c1baf52d80211f30c913c2` |
| Actions ZIP SHA-256 | `fd47f06510aef27d1d3f907c13dee7151ad47e5fba90b0c582f2bf2ee2d3fcd5` |

已在本机下载并分别核验 Actions ZIP 与 ISO 原文件大小和 SHA-256，从其中的
`build-info.json` 核对实际配方与安装器源码。新旧镜像的 comps 输入 JSON 完全一致。
`.5` 包清单新增 `isomd5sum-1:1.2.5-9.fc45`，另有 Fedora 仓库的 Ghostscript、
VLC PipeWire 插件和 `xxd` 更新。见
[构建 run 46255752296](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46255752296) 和
[ISO artifact 15308448589](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46255752296/artifacts/15308448589)。

## 从 `.4` 复现的问题

- `.4` 的 ISO 原始 SHA-256 和内置介质校验值可独立核对。UEFI 默认启动项实际停在
  `Media check failed!`。该 initrd 包含 `checkisomd5@.service`，其 `ExecStart`
  所需的 `/usr/bin/checkisomd5` 缺失。`.5` 将对应 Fedora RPM 加入 Live 镜像，构建
  会同时校验内置介质校验值、两类固件的自检菜单项和 initrd 可执行文件。
- `.4` 普通启动项进入 DDE 后，16 GB 虚拟盘旁出现 `/dev/zram0`。`lsblk` 把 zram
  报为 `disk`，全盘向导因此打开多盘页面，隐藏了加密选择。安装器 `0.3.0-0.4`
  在磁盘扫描中跳过 zram，系统仍可以将其用作 swap。
- `.4` 的保留分区测试通过布局、保留文件和硬盘图形登录检查，收尾时内核消息
  `sched: DL replenish lagged too much` 插入串口的诊断 JSON。原失败报告保留。
  测试代码提交 `615a2afbe4350aca9721296fa713f98e76c31ebb` 在同一时限内保留原始
  损坏记录，并重读一次诊断。新增回归覆盖第一次损坏后成功和连续两次损坏。同一份
  `.4` 的本机保留分区复测已通过，ESP 和 home 的 UUID、PARTUUID、起止扇区和
  样本文件 SHA-256 均通过核对。

`.5` 的 UEFI 默认启动项在本机经过实际校验进度，并进入 DDM。提取最终 initrd
确认校验工具和 unit 均存在。16 GB 全盘页显示 `/dev/vda` 与「加密系统」，分区
确认页显示 GPT、FAT32 ESP、ext4 `/boot` 和 LUKS2 内的 Btrfs 根分区。

安装器同一个提交的
[原生构建](https://github.com/Fedora-DDE-Remix/fedora-dde-installer/actions/runs/46255656994) 和
[PR 构建](https://github.com/Fedora-DDE-Remix/fedora-dde-installer/actions/runs/46255661094)
均通过了 Fedora 45 RPM 安装、挂载隔离和后端回归。ISO 在 compose 内根据固定提交
独立生成自己的安装器 RPM，其二进制与源码 RPM 校验值保存于镜像构建清单。

## 介质自检的串口记录

原构建 run 的加密小盘 job 在 Live 已到达 `fedora login:` 后仍等待 initrd 的
`PASS` 文本，最终超时，未开始分区。本机 SeaBIOS 的串口也记录了超过 99% 的自检
进度和 Live 登录提示，缺失最终结果行。
[原加密小盘 job](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46255752296/job/141331347547)。

测试提交 `eeefff3bb93a01f8f630ad60955a1488d6fdb0b4` 继续从原始介质自检项启动，
并在正常登录后核对 `rd.live.check` 和 dracut 实际挂载的 ISO9660 设备，执行一次
无进度输出的 `checkisomd5` 并验证真实返回码。本机实际 SeaBIOS/KVM 启动的
挂载源 `/dev/sr0` 返回 0，输出 `PASS`。
[同一 ISO 的测试 run](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198)
使用该测试提交，镜像构建来源和 SHA-256 仍对应上表。

## 本机 KVM 图形安装

使用 QEMU 8.2.10、OVMF、KVM、4 vCPU、8 GiB 内存和一块精确
16,000,000,000 字节的 VirtIO qcow2。先从原始 ISO 的默认自检项进入 DDM，随后
使用桌面安装快捷方式及 Live 账户完成 Polkit 认证。逐页选择简体中文、全盘安装和
「加密系统」，确认 LUKS2 分区计划，在同一 Live 会话配置账户、键盘和 Shanghai
时区，观察到完成页和 100% 状态。

关机前的 Live 控制台确认实际内核含 `rd.live.check`，`/dev/vda3` 为 `crypto_LUKS`，
其下没有活动的 dm-crypt 映射。zram 此时仍作为 swap 设备启用。通过 Live 控制台
正常关机，随后只附加同一个虚拟硬盘启动；QMP 块设备记录确认光驱无介质。

无 ISO 启动实际出现 initramfs 口令提示。systemd-cryptsetup 的本次启动日志记录了
一次错误口令拒绝，随后的正确口令解锁并进入 DDM。新账户通过密码登录中文
DDE，打开文件管理器。安装系统实际报告 UID 1000、`wheel`、`Enforcing`、LUKS
头版本 2 和 `crypttab` 密钥字段 `none`。`/` 与 `/home` 分别来自同一加密 Btrfs
内的 `root` 与 `home` 子卷，zram swap 保留。安装器修复及其 LUKS2 后端已通过原生
构建和该图形路径验证后合入。[安装器 PR #1](https://github.com/Fedora-DDE-Remix/fedora-dde-installer/pull/1)。

## 九组 CI 安装复测

九组均使用上表同一 ISO，以及 KVM、4 vCPU、8 GiB 内存和一块 512 字节逻辑扇区
的 VirtIO 磁盘。每组都经过原自检启动项，对实际挂载的 ISO9660 介质核对返回码，
并完成七个安装阶段、正常清理、拔掉 ISO 后的硬盘启动及真实 DDM 登录。

| 场景 | 结果与证据 |
| --- | --- |
| UEFI / GPT / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15308874023) |
| BIOS / GPT / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15309449678) |
| BIOS / MBR / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15310050812) |
| UEFI / XFS 根、独立 ext4 home 和 swap | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15310095505) |
| UEFI / 保留 ESP 和 ext4 home | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15309971115) |
| UEFI / 16 GB / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15310055668) |
| UEFI / 16 GB / LUKS2 / Btrfs | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15309254953) |
| BIOS / GPT / LUKS2 / ext4 | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15310431466) |
| UEFI / LUKS2 / XFS | [通过](https://github.com/Fedora-DDE-Remix/ISO-Build/actions/runs/46259231198/artifacts/15309783822) |

九份证据 ZIP 均已下载并核对大小及 SHA-256。各报告的 ISO 哈希相同，确认 Live 与
硬盘启动的 boot ID 不同，同一私有 mount namespace 贯穿七个安装阶段，结束时挂载
及 mapper 所有权清单为空。Live 和安装后均为 SELinux Enforcing，DDM 登录后桌面
画面稳定且未记录该用户的 `dde-shell` 崩溃。三个加密场景都通过了 initramfs 口令
解锁。保留场景的 ESP 与 home 通过身份、分区几何和样本内容核对。
[九组报告和证据 ZIP 的校验值](validation/45.20261127.5-results.json)。
