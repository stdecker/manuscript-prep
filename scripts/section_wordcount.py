"""Count words per section in a manuscript (.docx or .md/.txt).

Usage: python section_wordcount.py <file> [--json]

Sections are split on headings: Word paragraphs styled "Heading N" or "Title",
or Markdown lines starting with '#'. In .docx files, a short bold-only paragraph
is also treated as a heading, since many manuscripts use bold text instead of
heading styles. Text before the first heading is counted under "(front matter)".
"""
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
WORD_RE = re.compile(r"[A-Za-z0-9À-ɏͰ-Ͽ]+(?:[-'’.][A-Za-z0-9]+)*")


def count_words(text):
    return len(WORD_RE.findall(text))


def docx_paragraphs(path):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    body = root.find(W + "body")
    for p in body.iter(W + "p"):
        style = ""
        ppr = p.find(W + "pPr")
        if ppr is not None:
            ps = ppr.find(W + "pStyle")
            if ps is not None:
                style = ps.get(W + "val", "")
        runs = p.findall(".//" + W + "r")
        texts, all_bold = [], bool(runs)
        for r in runs:
            t = "".join(x.text or "" for x in r.findall(W + "t"))
            if not t.strip():
                continue
            texts.append(t)
            rpr = r.find(W + "rPr")
            if rpr is None or rpr.find(W + "b") is None:
                all_bold = False
        text = "".join(texts).strip()
        if not text:
            continue
        is_heading = bool(re.match(r"(?i)^(heading\s*\d|title)", style.replace("Heading", "heading ")))
        if not is_heading and all_bold and count_words(text) <= 8 and not text.endswith("."):
            is_heading = True
        yield text, is_heading


def md_paragraphs(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            if s.startswith("#"):
                yield s.lstrip("#").strip(), True
            else:
                yield s, False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    path = args[0]
    paras = docx_paragraphs(path) if path.lower().endswith(".docx") else md_paragraphs(path)
    sections, current = [], ["(front matter)", 0]
    for text, is_heading in paras:
        if is_heading:
            sections.append(current)
            current = [text, 0]
        else:
            current[1] += count_words(text)
    sections.append(current)
    sections = [s for s in sections if s[1] or s[0] != "(front matter)"]
    total = sum(s[1] for s in sections)
    if "--json" in sys.argv:
        print(json.dumps({"sections": [{"heading": h, "words": n} for h, n in sections], "total": total}, indent=2))
        return
    width = max([len(h) for h, _ in sections] + [10])
    for h, n in sections:
        print(f"{h[:60]:<{min(width, 60)}}  {n:>6}")
    print(f"{'TOTAL':<{min(width, 60)}}  {total:>6}")


if __name__ == "__main__":
    main()
