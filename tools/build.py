"""Inject courses.json into template.html to produce index.html (a single self-contained page)."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
data = (root / "courses.json").read_text().replace("</", "<\\/")
page = (root / "template.html").read_text().replace("/*DATA*/", data, 1)
(root / "index.html").write_text(page)
print("Wrote index.html")
