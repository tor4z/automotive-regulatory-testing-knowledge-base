# -*- coding: utf-8 -*-
import os, re, json, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(BASE, "wiki")

groups = [
    ("cn-policy", "中国国家政策与准入（工信部 / 公安部 / 交通运输部 / 市场监管总局 / 网信办）"),
    ("cn-standards", "中国国家标准：自动驾驶测试方法、安全要求、数据记录与信息安全"),
    ("cn-local", "地方性法规与实施细则（北京、上海、深圳/广东、江苏/浙江及其它省市）"),
    ("international", "国际法规：UNECE / EU / 美国 / 香港 / 日本 / 德国"),
    ("concepts", "跨来源主题：测试方法体系、时间线、中外对标、术语、数据与网络安全"),
]

lines = ["# Knowledge Base Index", "",
         "> 自动生成于 2026-12-25 · 39 篇编译文章 · 108 篇 raw 来源 · 详见 [WIKI_SCHEMA](../WIKI_SCHEMA.md) 与 [log](log.md)", ""]

count = 0
for topic, desc in groups:
    d = os.path.join(WIKI, topic)
    if not os.path.isdir(d):
        continue
    lines.append("## %s" % topic)
    lines.append("")
    lines.append(desc)
    lines.append("")
    lines.append("| Article | Summary | Updated |")
    lines.append("|---------|---------|---------|")
    for f in sorted(os.listdir(d)):
        if not f.endswith(".md"):
            continue
        txt = open(os.path.join(d, f), encoding="utf-8").read()
        title = re.search(r"^#\s+(.+)$", txt, re.M)
        title = title.group(1).strip() if title else f[:-3]
        m = re.search(r"##\s+概览\s*\n+([^\n]+)", txt)
        summary = m.group(1).strip() if m else ""
        summary = re.sub(r"\s+", " ", summary)[:70]
        if summary.endswith("。"):
            summary = summary[:-1]
        upd = re.search(r">\s*Updated:\s*(\d{4}-\d{2}-\d{2})", txt)
        upd = upd.group(1) if upd else "2026-12-25"
        lines.append("| [%s](%s/%s) | %s | %s |" % (title, topic, f, summary, upd))
        count += 1
    lines.append("")

lines.append("## 待补充 / 已知缺口")
lines.append("")
lines.append("- GB 44721-2026 正式全文（官方系统暂未上线预览；已有 2026-02 征求意见稿）")
lines.append("- GB/T 46896-2025、GB/T 46958-2025（测试场景；ISO 版权，无在线预览）")
lines.append("- UN R151（盲区监测；Wayback 快照暂不可用）")
lines.append("- GB/T 43267-2023（SOTIF；无在线预览）")
lines.append("")

open(os.path.join(WIKI, "index.md"), "w", encoding="utf-8").write("\n".join(lines))

log = """# Wiki Log

Append-only. 条目格式：`## [YYYY-MM-DD] ingest|query|lint | 标题`

## [2026-12-25] ingest | 全量入库：108 篇 raw 来源（PDF → raw md，含 21 篇 OCR）
- Disposition: New
- Raw: raw/ 目录 108 篇（cn-policy 11 / cn-standards 20 / cn-local 41 / cn-tech 11 / intl-un 10 / intl-eu 4 / intl-us 6 / intl-other 5）
- 生成 wiki 文章 39 篇（cn-policy 6 / cn-standards 13 / cn-local 6 / international 8 / concepts 6）
- OCR: macOS Vision，21 份图像版 PDF（839 页）：20 部国家标准 + 安徽省细则；OCR 文本写入对应 raw md（OCR: yes）

## [2026-12-25] lint | 初始化 lint
- 校验 index ↔ 文件一致、wiki 内部链接、raw 链接、orphan
"""
open(os.path.join(WIKI, "log.md"), "w", encoding="utf-8").write(log)
print("index articles:", count, "| log written")
