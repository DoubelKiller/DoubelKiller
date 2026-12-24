"""Offline smoke tests for the profile, case studies and preserved project links."""
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = {
    "luna-mobile-robot",
    "keyboard-robot-vision",
    "regbot-control-systems",
    "ecocar-electronics",
    "fpga-digital-design",
    "wind-turbine-control",
}


def links(doc):
    for line in doc.read_text(encoding="utf-8").splitlines():
        for md, html in re.findall(r'\]\(([^ )]+)\)|(?:src|href)="([^"]+)"', line):
            yield urlsplit(md or html)


def main():
    profile = ROOT / "README.md"
    errors = []
    featured = set()
    checked = 0
    docs = [profile, *sorted((ROOT / "projects").rglob("*.md"))]
    for doc in docs:
        for url in links(doc):
            path = unquote(url.path)
            if not path:
                continue
            if not url.netloc:
                target = doc.parent / path
            elif url.netloc == "github.com" and path.startswith("/DoubelKiller/"):
                parts = path.strip("/").split("/")
                if doc == profile and len(parts) >= 2:
                    featured.add(parts[1])
                if len(parts) < 5 or parts[1] != "DoubelKiller" or parts[3] != "main":
                    continue
                target = ROOT.joinpath(*parts[4:])
            else:
                continue
            checked += 1
            if not target.resolve().is_relative_to(ROOT) or not target.exists():
                errors.append(f"{doc.relative_to(ROOT)} links to missing {path}")
    if PROJECTS - featured:
        errors.append("Missing project links: " + ", ".join(sorted(PROJECTS - featured)))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {checked} local paths in {len(docs)} documents and all six project references.")


if __name__ == "__main__":
    main()
