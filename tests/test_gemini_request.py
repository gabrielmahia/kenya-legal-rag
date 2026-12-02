"""Regression guard: API keys go in request headers, never in URLs; no retired Gemini models."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAD = re.compile(r"\?key=|gemini-1\.5-flash\"|gemini-1\.5-flash-8b|\"gemini-2\.0-flash\"|'gemini-2\.0-flash'")


def test_no_key_in_url_and_no_retired_models():
    offenders = []
    for path in ROOT.rglob("*.py"):
        rel = path.relative_to(ROOT)
        if rel.parts[0] in {"tests", ".venv", "venv", "build", "dist"} or "site-packages" in rel.parts:
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            if BAD.search(line):
                offenders.append(f"{rel}:{n}: {line.strip()[:80]}")
    assert not offenders, "\n".join(offenders)
