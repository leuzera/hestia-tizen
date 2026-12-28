"""Check local inline links in tracked Markdown files from the repository root."""
import re
import subprocess
from pathlib import Path

files = set(subprocess.check_output(["git", "ls-files"], text=True).splitlines())
errors = []
for name in sorted(files):
    if not name.endswith(".md"):
        continue
    page = Path(name)
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        target = link.split("#", 1)[0]
        if not target or "://" in target:
            continue
        path = (page.parent / target).resolve()
        if not path.is_relative_to(Path.cwd()) or str(path.relative_to(Path.cwd())) not in files:
            errors.append(f"{page}: missing link target {target}")
if errors:
    raise SystemExit("\n".join(errors))
