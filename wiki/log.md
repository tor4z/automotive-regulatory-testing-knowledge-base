# Wiki Log

Append-only. 条目格式：`## [YYYY-MM-DD] ingest|query|lint | 标题`

## [2026-12-25] ingest | 全量入库：108 篇 raw 来源（PDF → raw md，含 21 篇 OCR）
- Disposition: New
- Raw: raw/ 目录 108 篇（cn-policy 11 / cn-standards 20 / cn-local 41 / cn-tech 11 / intl-un 10 / intl-eu 4 / intl-us 6 / intl-other 5）
- 生成 wiki 文章 39 篇（cn-policy 6 / cn-standards 13 / cn-local 6 / international 8 / concepts 6）
- OCR: macOS Vision，21 份图像版 PDF（839 页）：20 部国家标准 + 安徽省细则；OCR 文本写入对应 raw md（OCR: yes）

## [2026-12-25] lint | 初始化 lint
- 校验 index ↔ 文件一致、wiki 内部链接、raw 链接、orphan

## [2026-12-25] lint | 修复链接并复检通过
- 修复 concepts/china-vs-international.md 的 11 处跨 topic 链接（补 ../international/ 前缀）
- 补 raw/cn-tech/032（浙江检测项目）引用
- 复检：39 篇全入 index、0 断链、raw 108/108 被引用
