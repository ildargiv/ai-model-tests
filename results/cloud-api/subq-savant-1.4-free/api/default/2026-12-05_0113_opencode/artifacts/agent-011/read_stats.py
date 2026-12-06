"""AGENT-011: journal/counter audit via the app's own print_stats module (read-only).

Uses only read-only functions: has_password, lock_remaining, read_all, verify, today,
summary, by_printer, export_csv. Never changes the password, never edits the journal.
"""
import json
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent
REPO = pathlib.Path(r"C:\Программы\KopiTehnik-Print")
sys.path.insert(0, str(REPO))
import print_stats as ps  # noqa: E402

OUT = BASE / "audit"
OUT.mkdir(exist_ok=True)

recs = ps.read_all()
ok, bad = ps.verify()
stats = {
    "data_dir": str(ps._dir()),
    "journal_exists": ps._log_path().exists(),
    "journal_entries": len(recs),
    "admin_file_exists": ps._admin_path().exists(),
    "has_password": ps.has_password(),
    "lock_remaining_s": ps.lock_remaining(),
    "chain_verify": {"ok": ok, "first_bad_line": bad},
    "today": ps.today(),
    "summary": ps.summary(recs),
    "by_printer": {name: d for name, d in ps.by_printer(recs)},
}
(OUT / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
rows = ps.export_csv(str(BASE / "journal.csv"))
print(json.dumps({k: stats[k] for k in ("journal_exists", "journal_entries", "admin_file_exists", "has_password", "chain_verify", "today")}, ensure_ascii=False, indent=1))
print("summary periods:", stats["summary"]["periods"])
print("CSV rows:", rows, "->", BASE / "journal.csv")
