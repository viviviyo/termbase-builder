# termbase-builder · 中英科研术语库建设与维护

从给定材料建可回查的中英术语表：每条术语带定义、边界、别名、证据位置与收录状态；
无法确认的进待补证表，不凑数、不编引文。

> 参赛作品 · 玻尔 Playground 郑大分站赛 第二期 · 科研写作·专业领域中英术语库建设

## 快速开始

```bash
pip install -r requirements.txt

# 校验示例术语库（字段、ID 唯一、证据关联、状态）
python scripts/termbase.py validate examples/demo

# 扫描正文里的术语用法与词形变体
python scripts/termbase.py apply examples/demo/terms.json examples/demo/source-cards/S1.md
```

## 目录

```
SKILL.md                 三类任务协议（C01 审计 / C02 建表 / C03 维护）
scripts/
├── common.py            路径探测、容错读文件、result.json
└── termbase.py          术语库校验与正文一致性检查
assets/                  七个交付文件的空白模板
examples/demo/           自编示例：2 份来源卡、6 条术语、8 条证据、2 条待补证
tests/test_termbase.py   回归
```

## 示例数据说明

`examples/demo/` 是自编的多孔材料示例，用来演示字段、证据关联与维护记录，
**不是平台固定案例，也不是正式答案**。正式任务按 `input.json` 的领域与材料重建。

## 限制

- 不替代领域专家判断概念是否等价；
- 离线任务不声称完成联网检索；
- 结构校验通过不等于学术核验通过。
