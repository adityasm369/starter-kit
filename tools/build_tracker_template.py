#!/usr/bin/env python3
"""Build 05-tracker-template.xlsx from 05-tracker-schema.md using only the Python standard library.

Usage (from the kit root):  python3 tools/build_tracker_template.py
The workbook opens in Excel and imports into Google Sheets (File > Import) with formulas, dropdowns,
conditional formatting and frozen headers intact. Formulas avoid Sheets-only functions such as SPLIT.
"""
import pathlib, re, zipfile
from xml.sax.saxutils import escape

KIT = pathlib.Path(__file__).resolve().parent.parent
OUT = KIT / "05-tracker-template.xlsx"
ROWS = 500          # rows that get validation, formatting and guarded formulas

def col(n):  # 1-based column number to letters
    s = ""
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s

# ---- content -------------------------------------------------------------------------------
def rules_from_schema():
    text = (KIT / "05-tracker-schema.md").read_text(encoding="utf-8")
    part = text.split("## Rules tab text", 1)[1]
    rows = []
    for line in part.splitlines():
        m = re.match(r"^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if m and m.group(1) not in ("Topic", "---"):
            rows.append([m.group(1).replace("`", ""), m.group(2).replace("`", "")])
    assert len(rows) >= 10, "Rules table not found in the schema"
    return rows

GATES = [("G0", "Kickoff and setup"), ("G1", "Requirements"), ("G2", "Roadmap and phases"), ("G3", "Design"),
         ("G4", "Decomposition and sprint plan"), ("G5", "Sprint review (copy this row once per sprint, for example G5-S1)"),
         ("G6", "Validation"), ("G7", "Go-live"), ("G8", "Commercial launch"), ("G9", "30-day review")]
BACKLOG_HEAD = ["ID", "Type", "Parent", "Title", "What needs to be done", "Exit criteria", "Owner", "Evaluator", "Phase",
                "Sprint", "Priority", "Points", "Status", "Retries used", "Last evaluation", "Needs approval",
                "Approved by owner", "Done date", "Notes", "Depends on", "Risk tier", "Evidence", "Verification"]
def gate_rows():
    rows, prev = [], ""
    for gid, name in GATES:
        rows.append([gid, "Gate", "", f"Gate {gid}: {name}", f"Approve the gate pack in docs/gates/{gid}.md.",
                     "The gate pack lists every output of the stage with evidence links, and the project owner's decision is logged in the Approvals tab.",
                     "Chief of Staff", "Project owner", "", "", "P0", "", "To Do", 0, "", "Yes", "", "", "", prev, "High", "", "Review"])
        prev = gid
    return rows

# Guarded formulas: blank until the row's key cell is filled. {r} is the row number.
SPRINT_F = {"E": 'IF($A{r}="","",SUMIFS(Backlog!$L:$L,Backlog!$J:$J,$A{r}))',
            "F": 'IF($A{r}="","",SUMIFS(Backlog!$L:$L,Backlog!$J:$J,$A{r},Backlog!$M:$M,"Done"))',
            "G": 'IF($A{r}="","",E{r}-F{r})'}
BURN_F = {"C": 'IF($A{r}="","",ROUND(VLOOKUP($B{r},Sprints!$A:$E,5,FALSE)*(VLOOKUP($B{r},Sprints!$A:$D,4,FALSE)-$A{r})/(VLOOKUP($B{r},Sprints!$A:$D,4,FALSE)-VLOOKUP($B{r},Sprints!$A:$C,3,FALSE)),1))',
          "D": 'IF($A{r}="","",IF($A{r}>TODAY(),"",VLOOKUP($B{r},Sprints!$A:$E,5,FALSE)-SUMIFS(Backlog!$L:$L,Backlog!$J:$J,$B{r},Backlog!$M:$M,"Done",Backlog!$R:$R,"<="&$A{r})))'}
MATCH = 'ISNUMBER(SEARCH(","&Backlog!$A$2:$A$500&",",","&SUBSTITUTE($H{r}," ","")&","))*(Backlog!$A$2:$A$500<>"")'
ROAD_F = {"J": 'IF($H{r}="","",SUMPRODUCT(' + MATCH + '*(Backlog!$M$2:$M$500="Done")))',
          "K": 'IF($H{r}="","",LEN(SUBSTITUTE($H{r}," ",""))-LEN(SUBSTITUTE(SUBSTITUTE($H{r}," ",""),",",""))+1)',
          "L": 'IF($H{r}="","",IF(K{r}=0,0,J{r}/K{r}))',
          "M": 'IF($H{r}="","",IF(J{r}=K{r},"Done",IF(SUMPRODUCT(' + MATCH + '*(Backlog!$M$2:$M$500<>"To Do"))>0,"In progress","Not started")))',
          "N": 'IF($H{r}="","",IF(M{r}="Done","Done",IF(TODAY()>G{r},"Late",IF(TODAY()<F{r},"Upcoming",IF(M{r}="Not started","Start now","On track")))))'}

STATUSES = "To Do,In Progress,In Review,Retry,Needs Human Review,Blocked,Done"
SHEETS = [
  {"name": "Rules", "head": ["Topic", "Rule"], "widths": [22, 140], "wrap": "B", "data": rules_from_schema()},
  {"name": "Roadmap", "head": ["Step", "Milestone", "What happens", "Who acts", "Phase", "Start", "End", "Backlog items",
                               "Done when", "Items done", "Items total", "Progress", "Status", "On track?"],
   "widths": [6, 28, 44, 22, 12, 12, 12, 30, 40, 11, 11, 10, 13, 12], "formulas": ROAD_F, "fmt": {"L": 3, "F": 4, "G": 4},
   "cf": [("N", "Late", 5), ("N", "Start now", 6), ("N", "Done", 2), ("N", "On track", 4)]},
  {"name": "Backlog", "head": BACKLOG_HEAD,
   "widths": [9, 8, 8, 36, 44, 50, 18, 18, 10, 8, 8, 7, 18, 8, 10, 10, 12, 11, 50, 14, 10, 30, 12],
   "data": gate_rows(), "fmt": {"R": 4},
   "lists": {"B": "Epic,Story,Task,Gate,Change", "K": "P0,P1,P2", "M": STATUSES, "O": "Pass,Fail", "P": "Yes,No",
             "Q": "Approved,Rejected", "U": "Low,Medium,High", "W": "Test,Eval,Review"},
   "whole": ("N", 0, 2),
   "cf": [("M", "Needs Human Review", 0), ("M", "Retry", 1), ("M", "Done", 2)], "cf_expr": [("N", 'OR(N2<0,N2>2)', 3)]},
  {"name": "Approvals", "head": ["ID", "Date", "Gate or item", "Stage", "Decision", "Comments", "Follow-up items",
                                 "Decided by", "Model and tokens used"],
   "widths": [8, 11, 24, 18, 22, 60, 18, 16, 28], "fmt": {"B": 4},
   "lists": {"E": "Approved,Approved with comments,Changes requested,Rejected"}},
  {"name": "Defects", "head": ["ID", "Title", "Severity", "Linked item", "Found by", "Owner", "Status", "Opened", "Closed",
                               "Steps or evidence", "Issue link"],
   "widths": [8, 40, 10, 12, 16, 16, 12, 11, 11, 50, 30], "fmt": {"H": 4, "I": 4},
   "lists": {"C": "Critical,Major,Minor,Trivial", "G": "Open,In Progress,Fixed,Verified,Closed,Won't Fix"}},
  {"name": "Sprints", "head": ["Sprint", "Phase", "Start", "End", "Committed points", "Done points", "Remaining points", "Goal"],
   "widths": [8, 12, 12, 12, 16, 12, 16, 60], "formulas": SPRINT_F, "fmt": {"C": 4, "D": 4}},
  {"name": "Burndown", "head": ["Date", "Sprint", "Ideal remaining", "Actual remaining"],
   "widths": [12, 8, 16, 16], "formulas": BURN_F, "fmt": {"A": 4}},
]

# ---- XML writers ---------------------------------------------------------------------------
def cell(ref, value, style=0):
    s = f' s="{style}"' if style else ""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f'<c r="{ref}"{s}><v>{value}</v></c>'
    return f'<c r="{ref}"{s} t="inlineStr"><is><t xml:space="preserve">{escape(str(value))}</t></is></c>'

def sheet_xml(sh):
    head, data, forms, fmt = sh["head"], sh.get("data", []), sh.get("formulas", {}), sh.get("fmt", {})
    wrap_col = sh.get("wrap")
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
           '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>',
           '<sheetFormatPr defaultRowHeight="15"/><cols>']
    out += [f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(sh["widths"], 1)]
    out.append('</cols><sheetData>')
    out.append('<row r="1">' + "".join(cell(f"{col(i)}1", h, 1) for i, h in enumerate(head, 1)) + '</row>')
    last = max(len(data) + 1, ROWS if forms else 1)
    for r in range(2, last + 1):
        cells = []
        vals = data[r - 2] if r - 2 < len(data) else []
        for i in range(1, len(head) + 1):
            c = col(i); ref = f"{c}{r}"
            st = fmt.get(c, 2 if c == wrap_col else 0)
            if c in forms:
                cells.append(f'<c r="{ref}"{f" s={chr(34)}{st}{chr(34)}" if st else ""}><f>{escape(forms[c].format(r=r))}</f></c>')
            elif i - 1 < len(vals) and vals[i - 1] not in ("", None):
                cells.append(cell(ref, vals[i - 1], st))
        if cells: out.append(f'<row r="{r}">' + "".join(cells) + '</row>')
    out.append('</sheetData>')
    prio = 1
    for c, val, dxf in sh.get("cf", []):
        # Text equality as an expression: Google Sheets imports a cellIs rule as a numeric comparison.
        out.append(f'<conditionalFormatting sqref="{c}2:{c}{ROWS}"><cfRule type="expression" dxfId="{dxf}" priority="{prio}"><formula>{escape(c + "2=" + chr(34) + val + chr(34))}</formula></cfRule></conditionalFormatting>'); prio += 1
    for c, expr, dxf in sh.get("cf_expr", []):
        out.append(f'<conditionalFormatting sqref="{c}2:{c}{ROWS}"><cfRule type="expression" dxfId="{dxf}" priority="{prio}"><formula>{escape(expr)}</formula></cfRule></conditionalFormatting>'); prio += 1
    dv = [f'<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="{c}2:{c}{ROWS}"><formula1>"{escape(v)}"</formula1></dataValidation>'
          for c, v in sh.get("lists", {}).items()]
    if "whole" in sh:
        c, lo, hi = sh["whole"]
        dv.append(f'<dataValidation type="whole" operator="between" allowBlank="1" showErrorMessage="1" errorTitle="Retry cap" error="Retries used must be 0, 1 or 2." sqref="{c}2:{c}{ROWS}"><formula1>{lo}</formula1><formula2>{hi}</formula2></dataValidation>')
    if dv: out.append(f'<dataValidations count="{len(dv)}">' + "".join(dv) + '</dataValidations>')
    out.append('</worksheet>')
    return "".join(out)

def dxf(fill, bold=False, font_rgb=None):
    f = "<b/>" if bold else ""
    if font_rgb: f += f'<color rgb="{font_rgb}"/>'
    return f'<dxf>{"<font>" + f + "</font>" if f else ""}<fill><patternFill><bgColor rgb="{fill}"/></patternFill></fill></dxf>'

STYLES = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
  '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
  '<numFmts count="1"><numFmt numFmtId="164" formatCode="yyyy-mm-dd"/></numFmts>'
  '<fonts count="2"><font><sz val="11"/><name val="Arial"/></font><font><b/><sz val="11"/><name val="Arial"/></font></fonts>'
  '<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
  '<fill><patternFill patternType="solid"><fgColor rgb="FFE2E8F0"/><bgColor indexed="64"/></patternFill></fill></fills>'
  '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
  '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
  '<cellXfs count="5"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
  '<xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1"/>'
  '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf>'
  '<xf numFmtId="9" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/>'
  '<xf numFmtId="164" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/></cellXfs>'
  '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
  '<dxfs count="7">' + dxf("FFF8D7DA") + dxf("FFFFF3CD") + dxf("FFD4EDDA") + dxf("FFDC2626", font_rgb="FFFFFFFF")
  + dxf("FFDBEAFE") + dxf("FFF8D7DA", bold=True) + dxf("FFFFF3CD", bold=True) + '</dxfs></styleSheet>')

def build():
    n = len(SHEETS)
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
          '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
          + "".join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1, n + 1))
          + '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    wb = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
          + "".join(f'<sheet name="{s["name"]}" sheetId="{i}" r:id="rId{i}"/>' for i, s in enumerate(SHEETS, 1))
          + '</sheets><calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>')
    wbrels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              + "".join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1, n + 1))
              + f'<Relationship Id="rId{n + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct); z.writestr("_rels/.rels", rels)
        z.writestr("xl/workbook.xml", wb); z.writestr("xl/_rels/workbook.xml.rels", wbrels); z.writestr("xl/styles.xml", STYLES)
        for i, sh in enumerate(SHEETS, 1): z.writestr(f"xl/worksheets/sheet{i}.xml", sheet_xml(sh))
    print(f"Wrote {OUT.name}: {n} tabs, {len(SHEETS[0]['data'])} rules, {len(GATES)} gate rows")

if __name__ == "__main__":
    build()
