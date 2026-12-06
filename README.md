# Sloan Course Planner

A NUSMods-style timetable planner for MIT Sloan course bidding (Spring 2027).

- Search or scroll the full course list and add courses to a weekly timetable
- Clashes are highlighted (H3 and H4 classes at the same time don't clash)
- Switch sections by clicking a block, or with the dropdowns under "My courses"
- Total units (full term / H3 / H4) and units toward each certificate
- Picks are saved in your browser; "Copy list" copies a text summary

## Use

Open `index.html` in a browser. It's one self-contained file with the course data built in.

## Update the course data

1. Export the course browser to Excel.
2. Convert it to JSON (needs `openpyxl`):
   ```bash
   python3 tools/convert.py "Sloan Course Browser.xlsx" courses.json
   ```
3. Rebuild the page:
   ```bash
   python3 tools/build.py
   ```

Edit the page itself in `template.html`; `index.html` is generated from it.
