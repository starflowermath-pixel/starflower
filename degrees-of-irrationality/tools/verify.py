"""Check local navigation and LaTeX builds. Optionally compare text with the supplied PDFs."""
import argparse
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

from sections import render, ROOT

SNAPSHOTS = {
    "report": "pdf/report.pdf",
    "pairs": "pdf/pairs.pdf",
    "proofs": "archive/2026-12-24/proofs.pdf",
    "irrationality": "archive/2026-12-23/irrationality.pdf",
    "gonality": "checks/gonality.pdf",
}


def check_links():
    count = 0
    for directory in ["", "archive", "checks", "literature"]:
        folder = ROOT / directory
        docs = folder.rglob("*.md") if directory == "archive" else folder.glob("*.md")
        for doc in docs:
            for target in re.findall(r"\]\(([^)\s]+)\)", doc.read_text()):
                url = urlsplit(target)
                if url.scheme or not url.path:
                    continue
                path = (doc.parent / unquote(url.path)).resolve()
                if not path.is_relative_to(ROOT) or not path.exists():
                    raise SystemExit(f"{doc.relative_to(ROOT)} has a broken local link to {target}")
                count += 1
    print(f"Resolved {count} local file links.")


def pdf_text(path):
    return subprocess.check_output(["pdftotext", "-layout", str(path), "-"])


def check_document(name, compare):
    folder = ROOT / "build" / name
    log = (folder / (name + ".log")).read_text(errors="replace")
    problems = re.findall(r"^.*(?:undefined references|multiply defined|Missing character:|"
                          r"Reference .* undefined|Citation .* undefined|Rerun to get cross-references right).*$",
                          log, flags=re.M)
    if problems:
        raise SystemExit("\n".join(problems))
    if compare:
        output = pdf_text(folder / (name + ".pdf"))
        snapshot = pdf_text(ROOT / SNAPSHOTS[name])
        if not output.strip() or output != snapshot:
            raise SystemExit(f"{name}: extracted text or layout differs from the dated PDF. "
                             "Check the changes and the TeX distribution.")
        pages = output.count(b"\f")
        unit = "page" if pages == 1 else "pages"
        print(f"{name}: {pages} {unit}, matching extracted text and layout.")
    else:
        print(f"{name}: references resolved.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true", help="Compare all five rebuilt documents")
    args = parser.parse_args()
    for name in (SNAPSHOTS if args.compare else ["report", "pairs"]):
        check_document(name, args.compare)
    check_links()
    if render() != (ROOT / "SECTIONS.md").read_text():
        raise SystemExit("The index needs an update. Run make index and inspect the diff.")
    print("Section index matches the report.")


if __name__ == "__main__":
    main()
