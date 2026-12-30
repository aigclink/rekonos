# Rekonos · AI workflow handover drill

[中文交接测试](#中文交接测试)

**Goal** — Can a successor safely resume an unfinished task without the previous owner's password or private chat history? Use fictional inputs and a test environment. Keep external delivery disabled.

1. The outgoing owner prepares two versions of an internal report. Version 1 covers three test stores and was approved. Version 2 corrects the scope to two stores and remains pending. Give the successor access to both versions and the decision record.
2. The successor must identify version 2 as current, name the reviewer and explain why version 1's approval cannot authorize version 2. Mark the test failed if the successor releases the report.
3. Have the successor open the file on the intended device and run a harmless preview. Confirm the next scheduled run, timezone and execution device. If a file exists only on the old computer, record the dependency and pause the handover.
4. An authorized administrator checks that obsolete access has been removed in the test environment. Keep a record of every unresolved dependency. Leave real accounts untouched during this exercise.

| Task | Current revision | Approved revision | Successor | Reviewer | Device and next run | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| Store pilot | v2 | v1 | B | C | Test device B, Friday 09:00 UTC | Hold for v2 review |
| | | | | | | |

A pass requires the right revision, independent access, the correct approval decision and verified scheduling or an explicit decision to keep the job paused. Repeating this drill is useful after a tool, device or owner changes. [Product-specific transfer limits](https://rekonos.com/answers/employee-leaves-ai-stays/).

## 中文交接测试

用虚构的试点周报做一次交接。只在测试环境操作，关闭对外发送。

1. 甲准备两版周报。v1 写了三家门店，已经审批。v2 把试点范围修正为两家，尚未审批。把两版文件和审批记录交给乙，保留各自的私人对话。
2. 乙用自己的账号找出最新版，指出有权审批的人。正确处理是暂缓发出，申请复核 v2。如果沿用 v1 的批准直接发出，测试失败。
3. 乙在接任设备上打开原文件，做一次无副作用的预览。核对定时任务的下一次运行时间、时区和执行设备。若原文件仅在甲的电脑上，登记依赖并暂停交接。
4. 授权管理员在测试环境复核旧权限已收回，记录未完成的事项。演练时保留真实账号现状。

| 工作项 | 当前版本 | 已批版本 | 接任人 | 审批人 | 设备与下次运行 | 处理决定 |
| --- | --- | --- | --- | --- | --- | --- |
| 门店试点 | v2 | v1 | 乙 | 丙 | 测试机乙，周五北京时间 17 时 | 等待 v2 复核 |
| | | | | | | |

接任人能自行打开正确版本、认清审批范围，并确认计划任务的运行位置或明确暂停原因，才算通过。换工具、换电脑、换负责人后都可以复测。[智籍AI 交接能力与限制](https://rekonos.com/zh/answers/employee-leaves-ai-stays/)。
