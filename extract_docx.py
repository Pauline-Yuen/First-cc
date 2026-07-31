import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

path = Path(__file__).parent / "模型.docx"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

with zipfile.ZipFile(path) as z:
    root = ET.fromstring(z.read("word/document.xml"))

paragraphs = []
for p in root.iter(f"{W}p"):
    texts = [t.text or "" for t in p.iter(f"{W}t")]
    line = "".join(texts).strip()
    if line:
        paragraphs.append(line)

out = Path(__file__).parent / "模型_extracted.txt"
out.write_text("\n".join(paragraphs), encoding="utf-8")
print(f"Wrote {len(paragraphs)} paragraphs to {out}")
