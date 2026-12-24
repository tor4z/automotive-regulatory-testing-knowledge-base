# -*- coding: utf-8 -*-
"""Build LLM-wiki raw/ markdown layer from the PDF library.

- text-layer PDFs: text via pypdf
- image-only PDFs: text from OCR outputs ($OCR_DIR/out/<key>.txt)
Writes raw/<topic>/<idx>-<slug>.md with metadata header per karpathy-llm-wiki raw template.
"""
import json, os, re, shutil
from pypdf import PdfReader

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# OCR cache dir (ocr outputs + mapping.json + img_only.json); not part of the repo, set via env if elsewhere
OCR = os.environ.get("OCR_DIR", os.path.join(BASE, "tools", "ocr_cache"))
RAW = os.path.join(BASE, "raw")

E = json.load(open(os.path.join(BASE, "manifest.json"), encoding="utf-8"))
MAPPING = json.load(open(os.path.join(OCR, "out", "mapping.json"), encoding="utf-8"))
img_only = set(json.load(open(os.path.join(OCR, "img_only.json"), encoding="utf-8")))
key_by_rel = {rel: k for k, rel in MAPPING.items()}

TOPIC = [
    ("cn/01_政策法规/", "cn-policy"),
    ("cn/02_国家标准/", "cn-standards"),
    ("cn/03_地方性法规/", "cn-local"),
    ("cn/04_技术文件/", "cn-tech"),
    ("international/01_UNECE/", "intl-un"),
    ("international/02_EU/", "intl-eu"),
    ("international/03_US/", "intl-us"),
    ("international/04_香港/", "intl-other"),
    ("international/05_日本/", "intl-other"),
    ("international/06_德国/", "intl-other"),
]


def topic_of(path):
    for pref, t in TOPIC:
        if path.startswith(pref):
            return t
    return "misc"


def slug_of(idx, item):
    name = os.path.basename(item["path"])
    m = re.search(r"GB(?:/T)?\s*(\d+(?:\.\d+)?)\s*[-—]\s*(\d{4})", name)
    if m:
        pref = "gbt" if "GB/T" in name or "GB_T" in name else "gb"
        return pref + "-" + m.group(1) + "-" + m.group(2)
    m = re.search(r"UN[\s_]?R(\d{3})", name)
    if m:
        return "un-r" + m.group(1)
    m = re.search(r"(20\d{2})", name)
    year = m.group(1) if m else "nd"
    kind = {"cn-policy": "policy", "cn-local": "local", "cn-tech": "tech",
            "intl-un": "un", "intl-eu": "eu", "intl-us": "us", "intl-other": "intl"}.get(topic_of(item["path"]), "doc")
    return "%s-%s-%03d" % (kind, year, idx)


def clean(t):
    t = t.replace("\r", "\n")
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def text_of(item, key):
    p = os.path.join(BASE, item["path"])
    if item["path"] in img_only and key and os.path.exists(os.path.join(OCR, "out", key + ".txt")):
        t = open(os.path.join(OCR, "out", key + ".txt"), encoding="utf-8", errors="ignore").read()
        t = t.replace("<!-- page ", "<!-- OCR page ").replace(" -->", " -->")
        return clean(t), True
    r = PdfReader(p)
    parts = []
    for i, pg in enumerate(r.pages):
        try:
            s = pg.extract_text() or ""
        except Exception:
            s = ""
        parts.append("\n<!-- page %d -->\n%s" % (i + 1, s))
    return clean("\n".join(parts)), False


def main():
    if os.path.isdir(RAW):
        shutil.rmtree(RAW)
    os.makedirs(RAW, exist_ok=True)
    index = {}
    missing_ocr = []
    for idx, item in enumerate(E):
        topic = topic_of(item["path"])
        key = key_by_rel.get(item["path"])
        is_img = item["path"] in img_only
        if is_img and (key is None or not os.path.exists(os.path.join(OCR, "out", key + ".txt"))):
            missing_ocr.append(item["path"])
            continue
        txt, ocr = text_of(item, key)
        slug = slug_of(idx, item)
        fn = "%03d-%s.md" % (idx, slug)
        d = os.path.join(RAW, topic)
        os.makedirs(d, exist_ok=True)
        rel_pdf = os.path.relpath(os.path.join(BASE, item["path"]), d)
        header = [
            "# " + item.get("title", os.path.basename(item["path"])),
            "",
            "> Source: %s" % item.get("source", "—"),
            "> Local PDF: [%s](%s)" % (os.path.basename(item["path"]), rel_pdf.replace(" ", "%20")),
            "> Collected: 2026-12-25",
            "> Published: %s" % str(item.get("date", "Unknown")).split(" ")[0],
            "> Doc-No: %s" % item.get("doc_no", "—"),
            "> Org: %s" % item.get("org", "—"),
            "> Level: %s" % item.get("level", "—"),
            "> OCR: %s" % ("yes (macOS Vision, page-by-page)" if ocr else "no (PDF text layer)"),
            "",
            "---",
            "",
        ]
        content = "\n".join(header) + "\n" + txt + "\n"
        open(os.path.join(d, fn), "w", encoding="utf-8").write(content)
        index[item["path"]] = {"raw": "raw/%s/%s" % (topic, fn), "ocr": ocr, "topic": topic, "chars": len(txt)}
    json.dump(index, open(os.path.join(RAW, "_index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("raw files:", len(index), "missing OCR:", len(missing_ocr))
    for m in missing_ocr:
        print("  MISSING:", m)


if __name__ == "__main__":
    main()
