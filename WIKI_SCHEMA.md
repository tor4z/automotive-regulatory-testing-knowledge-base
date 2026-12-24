# 自动驾驶法规测试知识库 — LLM Wiki Schema

本文件是知识库的 **schema 层**：规定目录结构、页面格式与维护流程（ingest / query / lint）。
模式来源：[Karpathy「LLM Wiki」gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 与 [Astro-Han/karpathy-llm-wiki](https://github.com/Astro-Han/karpathy-llm-wiki) 的约定，按本领域（自动驾驶/智能网联汽车法规与测试）本地化。

## 三层架构

| 层 | 位置 | 所有者 | 说明 |
|---|---|---|---|
| 原始来源 | `raw/<topic>/<idx>-<slug>.md` | 不可变（只读） | 每份 PDF 对应的 markdown 原文：标题 + 元数据头（Source / Local PDF / Collected / Published / Doc-No / Org / Level / OCR）+ 正文。文本层 PDF 直接抽取；图像版 PDF 用 macOS Vision 逐页 OCR（`OCR: yes`）。 |
| 编译知识 | `wiki/<topic>/<article>.md` | LLM（本 agent） | 跨来源综合的持久页面：条款要点、对比、时间线。**人类读，LLM 写**。 |
| Schema | `WIKI_SCHEMA.md`（本文件） | 人与 LLM 共同演化 | 结构、格式、工作流约束。 |

原始 PDF 本体保留在 `cn/`、`international/`（见 `manifest.json`、`文件清单.md`）；`raw/` 中的每个 md 通过 `Local PDF` 链接回原 PDF。

## 目录约定

```
raw/                      不可变来源（108 篇 md）
  cn-policy/  cn-standards/  cn-local/  cn-tech/
  intl-un/  intl-eu/  intl-us/  intl-other/
  _index.json             路径 → raw 文件 / OCR 标记 / 字数
wiki/
  index.md                全局目录（每条：链接 + 一句话摘要 + Updated）
  log.md                  append-only 操作日志（## [YYYY-MM-DD] ingest|query|lint | 标题）
  cn-policy/              国家政策与准入
  cn-standards/           中国国家标准（测试方法、安全要求、数据记录等）
  cn-local/               地方性法规与细则
  international/          UNECE / EU / US / 其他
  concepts/               跨来源主题（测试方法体系、时间线、中外对标…）
```

## 页面格式（wiki 文章）

```markdown
# {标题}

> Sources: {机构/作者, YYYY-MM-DD; ...}
> Raw: [{来源1}](../../raw/{topic}/{file}.md); [{来源2}](../../raw/{topic}/{file}.md)
> Updated: {YYYY-MM-DD — 知识内容最后变更日}

## 概览
{一段话概括}

## {正文小节}
{综合、重组后的内容；关键数字/日期/引文必须能在 Raw 文件中找到}

## See Also
- [相关文章](other-article.md) / [跨 topic](../other/other.md)
```

- 文件相对链接：`wiki/<topic>/` 下的文章引用 `raw/` 用 `../../raw/<topic>/<file>.md`；引用同 topic 文章用 `article.md`，跨 topic 用 `../<topic>/article.md`。
- 冲突/过时：在相关断言下加 `> **Status: Disputed**` / `> **Status: Outdated** (YYYY-MM-DD)` 块，不悄悄改写历史。

## 事实锚定不变式（Grounding Invariant）

wiki 中每个关键事实（标准号、发布/实施日期、测试项目名称、阈值、条款号）必须能在该文章 `Raw:` 列出的 raw md 中原样找到（grep 可验证）。
- OCR 文本可能有识别噪声：写进 wiki 的关键数值需与 manifest 元数据或原始页面交叉确认；不确定的写"约/未确认"或不写精确值。
- 派生值（数量、差值）要给出构成。

## 操作

### Ingest（已批量执行 108 篇）
1. 把 PDF 文本（或 OCR）落成 `raw/<topic>/<idx>-<slug>.md`（含元数据头）。
2. Triage：New / Update / Disputed / No material。
3. Compile：新建或合并到 `wiki/<topic>/<article>.md`，更新 `wiki/index.md` 与 `wiki/log.md`。

### Query
1. 读 `wiki/index.md` 定位候选文章；再全文检索 `wiki/`（关键词+同义词）。
2. 综合回答，引用 wiki 页面（或 raw 行）。
3. 不写文件，除非用户要求归档（归档页放 `wiki/` 并在 index 标 `[Archived]`）。

### Lint
- 检查 index 与文件一致性、内部链接、Raw 链接是否有效、是否有孤儿页、关键概念是否缺页、OCR 失败/低质量页面。
- 本库的 lint 工具保存在 agent 的 scratch 工作区（`wiki_lint.py`），规则：index↔文件一致、链接存在、Raw 路径存在、孤儿页检测。

## 命名与日期

- raw 文件：`<manifest 序号:03d>-<slug>.md`，slug 取标准号（`gbt-40429-2021`、`gb-47955-2026`）、`un-r157` 或 `<kind>-<year>-<idx>`。
- wiki 文件：kebab-case 英文文件名，标题与正文中文。
- 日期统一 `YYYY-MM-DD`；只有年月时写 `YYYY-MM`。

## 版本说明

- 建档：2026-12-25（v1，108 篇 raw，覆盖 cn/ 与 international/ 全部文件；21 份图像版标准/细则已 OCR）。
