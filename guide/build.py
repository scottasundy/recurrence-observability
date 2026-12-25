"""Generate the offline guide using only the standard library and local evidence."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from independent import step
sys.path.pop(0)


def render():
    def rows(name):
        with (ROOT / "data" / (name + ".csv")).open(newline="") as source:
            return list(csv.DictReader(source))

    data = {
        "traces": [[int(r["site0"]) for r in rows("witness-traces")
                    if r["start"] == s] for s in ("64", "5231")],
        "protocols": {r["protocol"]: r for r in rows("protocols")},
        "base": [step(0, x)[1] for x in range(512)],
        "history": [r for r in rows("records") if r["sites"] == "1"],
    }
    template = Path(__file__).with_name("template.html").read_text(encoding="utf8")
    assert template.count("/*DATA*/") == 1
    return template.replace("/*DATA*/", json.dumps(data, separators=(",", ":")))


if __name__ == "__main__":
    (ROOT / "Explore-Recurrence.html").write_text(render(), encoding="utf8")
