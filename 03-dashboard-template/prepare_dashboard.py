#!/usr/bin/env python3
"""Fill the dashboard template for one project and write the store documents a Dashboard artifact needs.

Usage:
  python3 prepare_dashboard.py "<Project name>" <google-sheet-id> <out-dir>

Writes into <out-dir>: one JSON file per store document, plus writes.json, the list to pass as `writes`
to ArtifactData action "batch" on a new Dashboard artifact. Each entry points at its file by `file_path`.
"""
import json, pathlib, re, sys

name, sheet, out = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]).resolve()
if not re.fullmatch(r"[A-Za-z0-9_-]{20,}", sheet):
    sys.exit("That does not look like a Google Sheet ID (the long part of the sheet URL between /d/ and /edit).")
here = pathlib.Path(__file__).resolve().parent
link = f"https://docs.google.com/spreadsheets/d/{sheet}/edit"
out.mkdir(parents=True, exist_ok=True)

DATASETS = {
    "backlog":   ("Backlog",   "A:W", "Every epic, story, task and gate with its owner, evaluator, status, retries, dependencies, risk tier, evidence, verification method and points, read live from the Backlog tab."),
    "defects":   ("Defects",   "A:K", "Logged defects with severity, status and issue link, read live from the Defects tab."),
    "sprints":   ("Sprints",   "A:H", "Sprint dates and the sheet's committed, done and remaining points per sprint."),
    "burndown":  ("Burndown",  "A:D", "Ideal and actual remaining points per day per sprint, as the sheet calculates them."),
    "roadmap":   ("Roadmap",   "A:N", "The ordered roadmap steps with who acts, planned dates, and live progress, status and on-track signal calculated in the sheet from the Backlog."),
    "approvals": ("Approvals", "A:I", "Every gate decision by the project owner, with comments and the follow-up items it created, read live from the Approvals tab."),
}

docs = {("dash", "meta"): {"title": f"{name} delivery", "lang": "en"}}
for key, (tab, cols, desc) in DATASETS.items():
    docs[("datasets", key)] = {
        "title": tab, "description": desc, "link": link,
        "source": {"kind": "call", "connector": "Google Sheets", "tool": "get_values",
                   "args": {"spreadsheetId": sheet, "range": f"{tab}!{cols}"}},
    }
html = (here / "index.html").read_text(encoding="utf-8").replace("{{PROJECT_NAME}}", name)
docs[("files", "index.html")] = {"text": html}

writes = []
for (coll, doc), data in docs.items():
    path = out / f"{coll}__{doc.replace('.', '_')}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    writes.append({"op": "set", "collection": coll, "doc_id": doc, "file_path": str(path)})
(out / "writes.json").write_text(json.dumps(writes, indent=2), encoding="utf-8")
print(f"Wrote {len(writes)} documents to {out}. Pass writes.json as `writes` to ArtifactData batch.")
