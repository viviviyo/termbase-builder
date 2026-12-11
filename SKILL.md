---
name: termbase-builder
description: 建设、核验与维护中英科研术语库——从文献材料收集候选术语，核对概念对应与原文用法，合并重复词形，给每条术语写定义、使用边界、别名、证据位置与收录状态；无法确认的进待补证表。产出 terms.json、pending.json、sources.json、evidence.json、changes.json、run-log.json、summary.md。当用户要「建术语表」「统一中英译名」「核对术语出处」「维护旧词表」时使用。
version: 1.0.0
license: MIT
---

# termbase-builder：术语表的每条都要能回到原文

**一句话：概念对应优先于字面相似；每条术语必须有文献标识、短引文、具体位置和实际阅读范围。**

数量目标不是编造理由。达不到就写缺口，不补假条目。

## 一、平台契约

- 输入在 `/input`（`input.json` / `case.json` / `task.md` / `sources.json` / `source-cards/`）；
- 输出在 `/app/output`（或 `/app/outputs`、`/workspace/outputs`）；
- `result.json` 带 `case_id` 与 `output_contract` 全字段；
- 只用给定材料，不联网；读不到记 `missing` / `unread` / `access_failed` / `concept_mismatch`。

## 二、七个交付文件

| 文件 | 内容 |
| --- | --- |
| `terms.json` | 正式术语表：`id/zh/en/subfield/definition/boundary/aliases/evidence_ids/status` |
| `pending.json` | 待补证：候选表达、缺什么证据、为什么不能收、下一步查什么 |
| `sources.json` | 来源清单：文献标识、类型、版本、阅读范围、SHA-256（若有） |
| `evidence.json` | 逐条证据：`id/source/quote/locator/read_scope/term_ids` |
| `changes.json` | 维护记录：新增/修订/合并/待补证，含 before/after 与理由 |
| `run-log.json` | 实际执行：输入、工具、步骤、耗时、失败与未完成 |
| `summary.md` | 人读摘要：范围、数量、证据覆盖、缺口与维护建议 |

`status` 只取 `collected` / `pending` / `merged` / `revised`；`collected` 表示整理者收录，不代表学术核验通过。

## 三、三类任务

### C01｜旧表审计（audit）

1. 读旧表、旧证据、来源卡；逐条核对字段完整性、证据是否能定位、中英是否同一概念。
2. 输出整理后的 `terms.json`、`pending.json` 与 `changes.json`（每条问题写 before/after/理由）。
3. 不把模拟旧表当成自己的成果；旧表来源与版本写进 `sources.json`。

### C02｜从材料建新表（build）

1. 读任务范围（领域/子方向、概念主题、数量目标）与 `source-cards/`。
2. 抽候选：只从原文里找中英同现或同概念用法；关键词共现不算定义。
3. 核对概念：中文词与英文词必须在材料里指同一概念；不对应的记 `concept_mismatch`。
4. 给每条写：简要定义（用自己的话，不抄长句）、使用边界（不含什么）、别名、证据 ID。
5. 合并重复词形：能证明同概念才合并，保留合并去向与理由；不能证明的进 `pending.json`。
6. 数量不够就如实写缺口，不凑数。

### C03｜旧表维护（maintain）

1. 保留原版本与稳定 ID，输出新版本 + `changes.json`。
2. 逐条处理变更请求：补证、合并词形、核对边界、新增条目。
3. 访问受限时写 `access_failed`，不编引文、不静默删除。
4. 合并要写「合并到哪个 ID、原 ID 是否保留为别名」。

## 四、证据规则（硬判据）

每条 `evidence` 必须同时有：

- 文献标识（`source_id`，对应 `sources.json`）；
- **真实原文短引文**（`quote`，从材料里逐字复制，不改写）；
- 具体位置（`locator`：页码/章节/段落/行号）；
- 实际阅读范围（`read_scope`：全文/摘要/某节；不能写「已通读」但没有范围）。

一个术语至少 1 条证据；定义性术语建议 2 条（中英各一）。缺任何一项 → `pending.json`，不硬收。

## 五、脚本

```bash
# 校验字段、ID 唯一、证据关联、状态合法性
python scripts/termbase.py validate <术语库目录>

# 扫描正文中的中英术语用法与词形变体
python scripts/termbase.py apply terms.json <正文.txt>
```

校验通过只代表结构合规，不代表学术核验通过；`summary.md` 要分开写这两件事。

## 六、失败与降级

| 情况 | 处理 |
| --- | --- |
| 材料只有摘要/来源卡 | `read_scope` 写实际范围，不声称读过全文 |
| 来源打不开 | `access_failed` + 原因，不编引文 |
| 中英概念不对应 | `concept_mismatch`，进 pending |
| 同一词形多义 | 拆成不同 ID，各带证据 |
| 数量目标达不到 | 在 `summary.md` 写缺口与原因 |

## 七、交付前自查

- [ ] 每条术语有 zh/en/定义/边界/别名/证据/状态
- [ ] 每条证据有文献标识、逐字短引文、位置、阅读范围
- [ ] ID 唯一，证据引用不悬空
- [ ] 合并有理由与去向，未静默删除
- [ ] 数量缺口如实写，没有为凑数补假条目
- [ ] `run-log.json` 记录实际执行与未完成部分

## 八、局限

- 不替代领域专家判断概念是否等价；证据不足时只进 pending。
- 离线任务不声称完成联网检索；外部搜集能力需另做联网任务验证。
- 结构校验通过不等于学术核验通过。
