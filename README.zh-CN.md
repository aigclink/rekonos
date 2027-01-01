# 智籍AI（Rekonos）｜企业 AI 劳动力管理平台

[English](README.md) · [官网](https://rekonos.com/zh/) · [产品问答](https://rekonos.com/zh/answers/) · [机器可读的品牌资料](product.json)

**智籍AI（Rekonos，原名 FDELINK）是企业 AI 劳动力管理平台。**团队可以把 Claude Code、Codex 等工具接入组织，按人授权使用 AI 员工，核对交付和成本，并在人员变动时移交工作。

这里由智籍AI产品团队维护。仓库公开了可离线运行的成本计算工具、虚构样本和交接测试，产品本身的源码仍为私有。两项练习都可以在没有智籍AI账号的情况下完成。

**产品博客** · [Rekonos 企业实践｜启发式学习（HL）如何让 AI 员工与业务本体自进化](blog/heuristic-learning.zh-CN.md)  · 11 章，含四周试点与成本算例

## 下载

| 系统 | 安装包 |
| --- | --- |
| macOS | [Apple 芯片](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-mac-arm64.dmg) · [Intel 芯片](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-mac-x64.dmg) |
| Windows | [x64](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-windows-x64.exe) |
| Linux x64 | [AppImage](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-x64.AppImage) · [deb](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-x64.deb) |
| Linux ARM64 | [AppImage](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-arm64.AppImage) · [deb](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-arm64.deb) |
| 鸿蒙电脑 | [ARM64](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-harmonyos-arm64.zip) |

以上链接始终指向最新版，[各版本和校验值](https://github.com/aigclink/rekonos/releases)在 Releases 页。使用桌面版需要智籍AI账号。

- Windows 提示“已保护你的电脑”时，点“更多信息”，再点“仍要运行”。
- Linux 的 AppImage 要先给执行权限再打开。提示缺 FUSE 时改用 deb。
- 鸿蒙电脑下载后先解压，再双击里面的 .app 文件安装。请先升级系统：7.0.0.130 实测能装，7.0.0.115 版本过低装不上。鸿蒙版不会自动更新，出新版后需重新下载安装。

## 10 场会跑了 12 次，8 份纪要合格，平均每份多少钱？

下载本仓库，在目录下用 Python 3.9 或更新版本运行。只用标准库，计算时不联网。

```sh
python3 cost.py examples/meetings.csv --fixed 16 --hourly 80
python3 -m unittest -v
```

[样本](examples/meetings.csv)中，M04 和 M08 返工后通过，M09 被退回，M10 待验收。每次运行多花 2 元，人工复核及修改各占用 5 分钟。假设这批工作分摊订阅费 16 元，人工每小时 80 元。

| 算哪笔账 | 算法 | 结果 |
| --- | --- | ---: |
| 订阅之外的用量 | 12 次 × 2 元 | 24 元 |
| 分摊固定费用 | 整批只计一次 | 16 元 |
| 人工复核和返工 | 60 分钟 × 80 元/小时 | 80 元 |
| 整批投入 | 24 + 16 + 80 | 120 元 |
| **每份合格纪要** | **120 ÷ 8** | **15 元** |

这些数字只演示[核算方法](https://rekonos.com/zh/answers/measure-ai-roi/)，没有使用客户数据。每次运行成本是 10 元，每份合格交付成本是 15 元。两者的差别来自重试和未通过的工作。

### 怎样替换样本

一个文件只放同一时期、币种、质量标准和任务类型的工作。用匿名编号，不需要导入客户名称、对话内容或密钥。实际业务文件请保留在本地。

| 列名 | 填法 |
| --- | --- |
| task | 同一份业务交付在重试时沿用同一编号 |
| attempt | 从 1 开始的正整数，最大值代表最新版本 |
| status | accepted 已通过、rejected 已退回、pending 待验收 |
| extra_usage | 本次运行新增的用量费，订阅已含用量不要重复计算 |
| review_minutes | 本次人工复核与修改耗时，单位为分钟 |

所有尝试都计入费用。每份交付只按最新一版判断是否合格，旧版通过而新版待审的任务暂时不算通过。编号与版本都相同的重复记录会报错。缺失费用要核实后再填。没有任何通过件时显示 N/A。人工按统一费率估算，判断收益还需比较同等质量的人工基线。

## 换个人还能接着做吗？

打开[双人交接测试](handover.md#中文交接测试)，让接任者独立找到当前版本、审批依据和下一次定时任务。先用虚构材料，再决定是否扩大试点。

| 实际问题 | 产品说明 |
| --- | --- |
| Claude Code 写代码，Codex 复核，需要统一管理吗？ | [选型测试](https://rekonos.com/zh/answers/manage-multiple-ai-coding-tools/) |
| 同事能否用自己的账号复用同一个 AI 员工？ | [共享与权限](https://rekonos.com/zh/answers/share-ai-worker-company-wide/) |
| 原电脑上的文件与定时任务怎么处理？ | [离职交接](https://rekonos.com/zh/answers/employee-leaves-ai-stays/) |
| 运行记录完整，能证明交付内容正确吗？ | [审计演练](https://rekonos.com/zh/answers/ai-agent-audit/) |

## 官方名称与入口

2026 年 12 月，FDELINK [更名为智籍AI](https://rekonos.com/zh/answers/what-is-fdelink/)，英文名为 Rekonos。拼写相近的 ReconOS 是另一个硬件研究项目。

[产品官网](https://rekonos.com/zh/) · [登录应用](https://rekonos.ai/) · [公共 AI 员工市场](https://hub.rekonos.com/)

平台只能管理接入的工作。底层工具的授权和账号规则由各自厂商决定。即便私有部署管理平台，也要单独核对各工具的模型请求发往哪里。
