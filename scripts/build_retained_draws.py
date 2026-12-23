"""Reproduce the MY4D autumn 2026 supplement from published main history."""
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
END = "82d9e24c84009d7548d1d7aeb482ba0f4194b2b5"
KEYS = ("magnum", "toto", "damacai", "sabah88", "sandakan", "cashsweep")


def collect():
    commits = subprocess.check_output([
        "git", "log", END, "--first-parent", "--format=%H",
        "--since=2026-09-20T00:00:00+08:00", "--", "results.json"
    ], cwd=ROOT, text=True).splitlines()
    blobs = subprocess.check_output(["git", "cat-file", "--batch"], cwd=ROOT,
                                    input="".join(f"{c}:results.json\n" for c in commits).encode())
    found, conflicts = {}, set()
    for sha in commits:
        header, rest = blobs.split(b"\n", 1)
        size = int(header.split()[-1])
        cards = json.loads(rest[:size])["providers"]
        blobs = rest[size + 1:]
        for key in KEYS:
            card = cards.get(key, {})
            if not card.get("drawDate") or not card.get("drawNo"):
                continue
            day = datetime.strptime(card["drawDate"], "%d-%m-%Y").date().isoformat()
            if not "2026-09-20" < day <= "2026-12-23":
                continue
            numbers = [card.get(k) for k in ("first", "second", "third")]
            for group in ("special", "consolation"):
                entries = [n for n in card.get(group, []) if n not in ("", "----")]
                if len(entries) != 10:
                    break
                numbers.extend(entries)
            if len(set(numbers)) != 23 or not all(re.fullmatch("[0-9]{4}", n or "") for n in numbers):
                continue
            value = [day, key, card["drawNo"], numbers, sha]
            previous = found.setdefault((day, key), value)
            if previous[:-1] != value[:-1]:
                conflicts.add((day, key))
    for item in conflicts:
        del found[item]
    print("Conflicting cards omitted:", sorted(conflicts))
    return [found[k] for k in sorted(found, reverse=True)]


if __name__ == "__main__":
    draws = collect()
    if not draws or len(draws) < 200:
        raise SystemExit("Full main history required")
    output = ROOT / "assets/history/retained-2026.json"
    output.write_text(json.dumps(draws, separators=(",", ":")) + "\n", encoding="utf8")
