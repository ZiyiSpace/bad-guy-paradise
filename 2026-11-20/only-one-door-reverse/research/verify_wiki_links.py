"""Check local Wiki link destinations; not a gameplay validation."""
import re
from pathlib import Path

wiki = Path(__file__).resolve().parents[3] / "code-wiki"
checked = 0
errors = []
for path in wiki.glob("*.md"):
    for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in target or target.startswith("#"):
            continue
        file = target.split("#", 1)[0]
        if file and not (path.parent / file).exists():
            errors.append(f"{path.name}: {target}")
        checked += 1
assert not errors, "\n".join(errors)
print(f"checked {checked} local Wiki links")
