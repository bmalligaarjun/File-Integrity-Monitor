import hashlib
import json
from pathlib import Path
from datetime import datetime

FOLDER = Path("watched")
BASELINE = Path("baseline.json")

def scan():
    result = {}
    for path in FOLDER.rglob("*"):
        if path.is_file():
            name = path.relative_to(FOLDER).as_posix()
            result[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result

if not FOLDER.is_dir():
    raise SystemExit("Create a 'watched' folder first.")

current = scan()

if not BASELINE.exists():
    BASELINE.write_text(json.dumps(current, indent=2))
    print(f"Baseline created for {len(current)} files")
else:
    old = json.loads(BASELINE.read_text())
    added = current.keys() - old.keys()
    deleted = old.keys() - current.keys()
    modified = {n for n in current.keys() & old.keys() if current[n] != old[n]}

with open("changes.log", "a", encoding="utf-8") as log:
        for label, names in [("ADDED", added), ("DELETED", deleted), ("MODIFIED", modified)]:
            for name in sorted(names):
                stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                entry = f"{stamp} {label}: {name}"
                print(entry)
                log.write(entry + "\n")

if not (added or deleted or modified):
        print("No changes")
