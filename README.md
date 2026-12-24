# 自动驾驶汽车法规测试知识库（PDF 库 + LLM Wiki）

本目录收录「自动驾驶 / 智能网联汽车」法规与测试相关的中外官方文件，并以 **LLM Wiki** 模式（Karpathy *LLM Wiki* gist + `karpathy-llm-wiki` 约定）把 108 份 PDF 编译成可检索、可溯源、可持续维护的知识库。

- 根目录：本仓库根目录（文中路径均相对仓库根）
- 建档：2026-12-24（PDF 库扩充至 108 份）；2026-12-25 建立 LLM Wiki 层
- 远程仓库（待推送）：`git@github.com:tor4z/automotive-regulatory-testing-knowledge-base.git`
- 统计：**108 份 PDF**（中国 83 + 国际 25）→ **108 篇 raw md** → **39 篇 wiki 文章**；其中 **21 份图像版 PDF（839 页）已 OCR**（macOS Vision）

## 三层结构（LLM Wiki）

| 层 | 位置 | 说明 |
|---|---|---|
| PDF 原件 | `cn/`、`international/` | 官方 PDF（来源见 `manifest.json` / `文件清单.md`）；其中 20 部国标 + 安徽省细则为图像版（已 OCR） |
| **raw**（不可变来源） | `raw/<topic>/*.md` | 每份 PDF 的 markdown 文本（文本层抽取或 OCR，标 `OCR: yes`）+ 元数据头（Source / Local PDF / Published / Doc-No / Org / Level） |
| **wiki**（编译知识） | `wiki/<topic>/*.md`、`wiki/index.md`、`wiki/log.md` | LLM 维护的 39 篇文章（政策 6 / 国标 13 / 地方 6 / 国际 8 / 主题 6），带 `Sources / Raw / Updated` 头与 `See Also` 互链 |
| **schema** | `WIKI_SCHEMA.md` | 目录约定、页面格式、ingest / query / lint 流程与「事实锚定」规则 |
| 工具 | `tools/` | `ocr.swift`、`build_raw.py`、`make_index.py`、`wiki_lint.py` |

## 目录结构

```
automotive-regulatory-testing-knowledge-base/
├── README.md   文件清单.md   manifest.json   WIKI_SCHEMA.md
├── cn/                        原始 PDF：01_政策法规(11) 02_国家标准(20) 03_地方性法规(41) 04_技术文件(11)
├── international/             原始 PDF：01_UNECE(10) 02_EU(4) 03_US(6) 04_香港(1) 05_日本(3) 06_德国(1)
├── raw/                       108 篇 raw md：cn-policy 11 / cn-standards 20 / cn-local 41 / cn-tech 11 / intl-* 25
├── wiki/
│   ├── index.md               全局目录（39 条：链接 + 摘要 + Updated）
│   ├── log.md                 append-only 操作日志
│   ├── cn-policy/    (6)      道路测试规范、准入试点、产品准入/OTA、数据安全、沙盒、其他政策
│   ├── cn-standards/ (13)     分级、术语、通用要求、ODC、仿真/场地/道路试验、运行安全、组合驾驶辅助、DSSAD、信息安全等
│   ├── cn-local/     (6)      北京、上海、深圳/广东、江苏/浙江、其他省市、地方规则矩阵
│   ├── international/(8)      UN R157 / R171 / R155-156 / ADAS 法规群 / EU 2022-1426 / GSR+AI Act+UK / US / 港日德
│   └── concepts/     (6)      测试方法体系、法规时间线、中外对标、数据与网络安全、术语、分级角色
└── tools/                     ocr.swift  build_raw.py  make_index.py  wiki_lint.py
```

## 从这里开始

1. 打开 [`wiki/index.md`](wiki/index.md)（39 篇文章目录）。
2. 文章头的 `Raw:` 指向 `raw/` 文本；`raw` 头部 `Local PDF:` 指向原始 PDF。
3. `文件清单.md` 列明每份 PDF 的来源 URL、获取方式、页数、大小。
4. 检索：`grep -r "关键词" wiki/ raw/`（图像版国标的文字已在 raw 中）。

## 核心文件速览（测试相关）

| 类别 | 文件 | 说明 |
|---|---|---|
| 国家测试规范 | 智能网联汽车道路测试与示范应用管理规范（试行）（2021） | 道路测试/示范应用基本管理规范 |
| 准入管理 | 准入管理意见（2021）；准入和上路通行试点实施指南（2023）；产品准入、召回及 OTA 通知（2025） | 准入与试点测试/评估要求 |
| 数据/OTA/沙盒 | 汽车数据安全管理若干规定（试行）（2021）；OTA 召回监管通知（2020）；汽车安全沙盒监管制度（2022） | 数据合规、OTA 备案、沙盒监管 |
| 场地试验 | **GB/T 41798-2022** 自动驾驶功能场地试验方法及要求 | 8 类试验项目，3 次通过 |
| 分级 / 系统 | **GB/T 40429-2021** 分级；**GB/T 44721-2024** 通用技术要求；**GB/T 45312-2025** ODC | 分级、通用要求、ODC |
| 试验方法系列 | **GB/T 44719-2024** 道路试验；**GB/T 47025-2026** 仿真试验；GB/T 47031-2026 自动泊车；GB/T 44461.1/.2-2024 组合驾驶辅助；GB/T 43766-2024 / GB/T 44850-2024 运行安全测试；GB/T 43758.1/.2-2024 测试环境；GB/T 43119-2023 封闭场地；GB/T 44373-2024 术语；GB/T 44464-2024 汽车数据 | 场地/道路/仿真/运行安全/环境/场地建设等 |
| 组合驾驶辅助 | **GB 47955-2026** 组合驾驶辅助系统安全要求 + 汽标委应用指南（56 页） | 2027-01-01 实施 |
| 自动驾驶系统 | **GB 44721-2026** 自动驾驶系统安全要求（正文待上线；有征求意见稿） | 2027-07-01 实施，代替 GB/T 44721-2024 |
| 数据记录/信息安全/OTA | **GB 44497-2024** DSSAD；**GB 44495-2024** 整车信息安全；**GB 44496-2024** 软件升级 | 2026-01-01 实施；各附第 1 号修改单（报批稿） |
| 行业测试规程 | 智能网联汽车自动驾驶功能测试规程（试行）（2018） | 早期行业测试规程 |
| 地方 | 北京条例 + 5 件配套办法；上海办法（沪府令60号）+ 浦东无驾驶人规定；深圳条例 + 2026 细则；广州条例 + 办法；杭州/武汉/无锡条例；粤/苏/浙/鲁/冀/豫/皖/湘/吉/蒙/云 + 南京/苏州/无锡/嘉兴/重庆/天津/成都/福州/昆明/贵阳/珠海/景德镇/巴彦淖尔/安阳/西咸新区 | 各地测试与示范应用规则 |
| 国际 | UN R79 / R152 / R155 / R156 / R157 / R158 / R159 / R160 / R171；EU 2022/1426、EU 2019/2144、EU 2024/1689（AI Act）、UK AV Act 2024；FMVSS 127、California 13 CCR 227；香港 CoP；日本 MLIT 指南×3；德国 AFGBV | 对标国际 ADAS/ADS 测试要求 |

## 获取方式与可信度说明

1. **官方 PDF 直链**：gov.cn / miit.gov.cn / catarc.org.cn / std.samr.gov.cn / gd.gov.cn / gzpc.gov.cn / hzrd.gov.cn / dmv.ca.gov / td.gov.hk / legislation.gov.uk / file.caam.org.cn 等。
2. **官方网页打印为 PDF**：中国政府网、交通运输部及各地政府网 HTML（Chrome 打印）。
3. **国家标准全文公开系统（openstd.samr.gov.cn）在线预览拼合**：官方免费在线预览；「下载标准」需图形验证码（未破解），PDF 为图像版（无文本层）——已用 macOS Vision 逐页 OCR 得到 `raw/` 文本。
4. **Wayback / EUR-Lex 快照**：UNECE 官网有 Cloudflare 拦截，采用 Internet Archive 官方 PDF 快照或 EUR-Lex 官方公报（快照日期见 manifest）。
5. **转载来源**：成都 2024 细则（成都市汽车行业协会）、武汉条例（长江日报）、OTA 通知（商务部全球法规网）、内蒙古办法（鄂尔多斯工信局）。

## 待补充 / 已知缺口

- GB 44721-2026 正式全文（官方系统暂未上线预览；已有 2026-02 征求意见稿与编制说明）
- GB/T 46896-2025、GB/T 46958-2025（测试场景；ISO 版权，无在线预览）
- GB/T 43267-2023（SOTIF；无在线预览）
- UN R151（盲区监测；Wayback 快照暂不可用）
- 西咸新区细则为征求意见稿；安徽省细则为扫描图像版（已 OCR）

## 推送到 GitHub（不包含 PDF）

远程：`git@github.com:tor4z/automotive-regulatory-testing-knowledge-base.git`（分支 `master`）。
**PDF 不上传**：`.gitignore` 忽略 `*.pdf`，108 份 PDF 仅保留在本地 `cn/`、`international/`；仓库只包含 `raw/`（108 篇文本）、`wiki/`（39 篇文章 + index/log）、`manifest.json`、`文件清单.md`、`WIKI_SCHEMA.md`、`tools/`、`README.md`、`LICENSE`（约 8 MB）。

```bash
git add -A && git commit -m "Update raw/wiki"
git push origin master
```

> 说明：为规避标准文本版权风险，国家标准等 PDF 正文不进入公开仓库；需要原件时按 `manifest.json` 的 `source` 字段到官方来源获取（标准可在 openstd.samr.gov.cn 在线预览）。
