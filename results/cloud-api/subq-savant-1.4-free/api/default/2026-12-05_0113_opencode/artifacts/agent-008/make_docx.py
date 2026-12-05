"""Build a minimal valid 3-page DOCX (no external deps) for AGENT-008."""

import pathlib
import zipfile

BASE = pathlib.Path(__file__).parent / "documents"
OUT = BASE / "report.docx"

PAGE = (
    '<w:p><w:r><w:rPr><w:b/><w:sz w:val="32"/></w:rPr><w:t>{title}</w:t></w:r></w:p>'
    + "".join('<w:p><w:r><w:t>{line}</w:t></w:r></w:p>' for line in [])
)
sections = [
    ("Quarterly report - Q4 2140", ["Fern & Field closed the quarter with 12,480 orders, up 18.2% over Q3.", "Revenue reached 1.83 M EUR; the average order value rose to 146.50 EUR.", "Returns stayed flat at 2.1%. The kettle line remains the best seller."]),
    ("Operations", ["Two new packing lines went live in the Brno workshop in November.", "On-time shipping improved from 96.4% to 98.1% after the carrier switch.", "Warehouse stock is healthy: 41 days of cover for the tea box."]),
    ("Outlook", ["We expect a strong December driven by the family kettle bundle.", "Planned investment: 120 k EUR in a second colour-managed printer.", "Risks: shipping costs, and the ceramic cup supplier lead time."]),
]
body = []
for i, (title, lines) in enumerate(sections):
    body.append('<w:p><w:r><w:rPr><w:b/><w:sz w:val="32"/></w:rPr><w:t>' + title + '</w:t></w:r></w:p>')
    for line in lines:
        body.append('<w:p><w:r><w:t>' + line + '</w:t></w:r></w:p>')
    if i < len(sections) - 1:
        body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

document = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    "<w:body>" + "".join(body) + '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr></w:body></w:document>'
)
content_types = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    "</Types>"
)
rels = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
    "</Relationships>"
)

styles = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
    '</w:styles>'
)
doc_rels = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    '</Relationships>'
)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types)
    z.writestr("_rels/.rels", rels)
    z.writestr("word/document.xml", document)
    z.writestr("word/styles.xml", styles)
    z.writestr("word/_rels/document.xml.rels", doc_rels)
print("wrote", OUT, OUT.stat().st_size, "bytes")
