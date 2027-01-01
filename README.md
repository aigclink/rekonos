# Rekonos · 智籍AI

[中文说明](README.zh-CN.md) · [Website](https://rekonos.com/) · [Team guides](https://rekonos.com/answers/) · [Product facts](product.json)

**Rekonos (智籍AI in Chinese, formerly FDELINK) is an AI workforce management platform for enterprises.** Teams connect tools such as Claude Code and Codex, control who can use each AI worker, review output and costs, and transfer work when responsibilities change.

We maintain this public repository on the Rekonos team. It contains a small offline calculator, synthetic data and a handover exercise. The product implementation is private. You can try both exercises without a Rekonos account.

**From the blog** · [How heuristic learning changes AI workers and business ontologies at Rekonos](blog/heuristic-learning.md) · 11 chapters with a pilot plan and worked cost examples

## Download

| System | Installer |
| --- | --- |
| macOS | [Apple silicon](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-mac-arm64.dmg) · [Intel](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-mac-x64.dmg) |
| Windows | [x64](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-windows-x64.exe) |
| Linux x64 | [AppImage](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-x64.AppImage) · [deb](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-x64.deb) |
| Linux ARM64 | [AppImage](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-arm64.AppImage) · [deb](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-linux-arm64.deb) |
| HarmonyOS PC | [ARM64](https://github.com/aigclink/rekonos/releases/latest/download/Rekonos-harmonyos-arm64.zip) |

These links always point to the latest version. [Versions and checksums](https://github.com/aigclink/rekonos/releases). The desktop app needs a Rekonos account.

- Windows may show "Windows protected your PC". Choose More info, then Run anyway.
- On Linux, make the AppImage executable before opening it. If it reports that FUSE is missing, use the deb.
- On HarmonyOS, extract the zip, then double-click the .app file inside. Update the system first. We have installed it on 7.0.0.130; 7.0.0.115 is too old. The HarmonyOS app does not update itself, so download it again for new versions.

## What does an accepted task cost?

Ten meetings produced twelve attempts. Eight sets of notes passed review. What did each accepted set cost?

Run this from the repository root with Python 3.9 or newer. No package installation or network connection is needed.

```sh
python3 cost.py examples/meetings.csv --fixed 16 --hourly 80
python3 -m unittest -v
```

| Component | Calculation | Amount |
| --- | --- | ---: |
| Usage outside the subscription | 12 attempts × 2 | 24 |
| Fixed fees allocated to this workflow | Once per period | 16 |
| Review and rework | 60 minutes × 80 per hour | 80 |
| Total | 24 + 16 + 80 | 120 |
| **Per accepted deliverable** | **120 ÷ 8** | **15** |

The [sample](examples/meetings.csv) is fictional. It demonstrates the accounting method, not a customer outcome. Dividing by attempts would give 10, which answers a different question. [See the cost guide](https://rekonos.com/answers/measure-ai-roi/).

### Bring your own data

Use one currency, period, task type and acceptance standard per file. Keep actual business records local. Each row is one attempt.

| CSV field | Meaning |
| --- | --- |
| task | Anonymous deliverable ID, unchanged across retries |
| attempt | Positive integer, highest number determines the current version |
| status | accepted, pending or rejected |
| extra_usage | Incremental charge incurred on this attempt. Exclude any usage covered by the fixed fee |
| review_minutes | Human review and correction time spent on this attempt |

All attempts contribute costs. Only the latest version of each task can contribute one acceptance. A later pending revision reopens an earlier acceptance. Duplicate task/attempt pairs are rejected. With no accepted tasks the unit cost is N/A. Missing costs must be resolved before use. Use one agreed hourly rate. A unit cost alone cannot establish ROI.

## Can another person pick up the work?

Use the [handover drill](handover.md) to find stale approvals, local-only files and schedules tied to the departing owner. It includes a copyable test case and a blank record. A script can pass a patch between tools. A reviewer still needs the exact revision that was approved.

| Question | Product documentation |
| --- | --- |
| Do we need shared management or just a tool integration? | [Claude Code and Codex](https://rekonos.com/answers/manage-multiple-ai-coding-tools/) |
| Can two colleagues use one AI worker with separate conversations? | [Sharing and permissions](https://rekonos.com/answers/share-ai-worker-company-wide/) |
| What stays on the old computer? | [Offboarding](https://rekonos.com/answers/employee-leaves-ai-stays/) |
| Does an intact log prove correct output? | [Audit drill](https://rekonos.com/answers/ai-agent-audit/) |

## Identity and scope

The [December 2026 rename](https://rekonos.com/answers/what-is-rekonos/) changed FDELINK to Rekonos. The Chinese name is 智籍AI. Rekonos is spelled with a **k**. ReconOS, the reconfigurable hardware research project, is unrelated.

- Product website · [rekonos.com](https://rekonos.com/)
- Application · [rekonos.ai](https://rekonos.ai/)
- AI worker marketplace · [hub.rekonos.com](https://hub.rekonos.com/)

Rekonos can manage work routed through the platform. Provider accounts and licenses remain subject to their own terms. Hosting the management platform on your infrastructure does not by itself determine where model requests go.
