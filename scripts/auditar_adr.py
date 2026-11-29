"""Audita si algún ADR aceptado se editó después de aceptarse (S17).

Regla del curso (CONTRATO §4): un ADR aceptado no se edita; si la decisión
cambia, se escribe otro y el anterior se marca como reemplazado.

Para cada archivo de docs/adr/ recorre su historial (con renombres) y busca el
primer commit en que su línea de estado empieza por «Aceptad» o «Aprobad».
Después de ese commit cuenta las líneas que cambiaron, sin la línea de estado,
que es la única que la regla permite tocar.

Uso, desde la raíz del repositorio:  python scripts/auditar_adr.py .
"""

import difflib
import re
import subprocess
import sys
from pathlib import Path

repo = Path(sys.argv[1])
ACCEPTED = re.compile(r"estado\W*\s*(aceptad|aprobad)", re.I)
# Solo la línea «Estado:», no frases como «Estado de la validación…».
STATUS = re.compile(r"^\W*\**\s*estado\s*\**\s*:", re.I)


def git(*args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    ).stdout


def history(path):
    out = git("log", "--follow", "--reverse", "--format=@%H %cs %s", "--name-only", "--", path)
    entries, current = [], None
    for line in out.splitlines():
        if line.startswith("@"):
            sha, date, subject = line[1:].split(" ", 2)
            current = [sha, date, subject, None]
            entries.append(current)
        elif line.strip() and current is not None and current[3] is None:
            current[3] = line.strip()
    return entries


def content(sha, path):
    return git("show", f"{sha}:{path}").splitlines()


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

rows = []
for adr in sorted((repo / "docs/adr").glob("0*.md")):
    rel = adr.relative_to(repo).as_posix()
    hist = history(rel)
    accepted_at = None
    prev = None
    edits = []
    for sha, date, subject, path in hist:
        lines = content(sha, path or rel)
        status_lines = [l for l in lines if STATUS.match(l.strip())]
        is_accepted = any(ACCEPTED.search(l) for l in status_lines)
        if accepted_at is not None and prev is not None:
            # Contra el padre del commit: el commit anterior del historial del
            # archivo puede estar en otra rama.
            parent = content(f"{sha}^", path or rel) or prev
            a = [l.rstrip() for l in parent if not STATUS.match(l.strip())]
            b = [l.rstrip() for l in lines if not STATUS.match(l.strip())]
            changed = sum(
                1
                for d in difflib.unified_diff(a, b, lineterm="", n=0)
                if d[:1] in "+-" and not d.startswith(("+++", "---"))
            )
            if changed:
                edits.append((sha[:7], date, changed, subject[:70]))
        if accepted_at is None and is_accepted:
            accepted_at = (sha[:7], date)
        prev = lines
    rows.append((adr.name, accepted_at, edits))

for name, accepted_at, edits in rows:
    acc = f"{accepted_at[0]} {accepted_at[1]}" if accepted_at else "nunca aceptado en el historial"
    print(f"{name} | aceptado: {acc} | ediciones de contenido después: {len(edits)}")
    for e in edits:
        print(f"    {e[0]} {e[1]} {e[2]} líneas · {e[3]}")
