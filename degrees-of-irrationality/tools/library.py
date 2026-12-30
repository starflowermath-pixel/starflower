"""Local page search. Only an explicit fetch requests a paper from arXiv."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".math-cache"
ARXIV = re.compile(r"arXiv:\s*(\d{4}\.\d{4,5}(?:v\d+)?)")


def papers():
    for directory in (ROOT / "papers", CACHE / "papers"):
        for file in sorted(directory.rglob("*")):
            if file.suffix.lower() == ".pdf" and file.is_file():
                yield file


def pages(file, *, index=False):
    with file.open("rb") as stream:
        if b"%PDF-" not in stream.read(1024):
            raise ValueError("no PDF header")
        stream.seek(0)
        name = hashlib.file_digest(stream, "sha256").hexdigest()
    cached = CACHE / "text" / (name + ".txt")
    if cached.is_file():
        return cached.read_text(encoding="utf-8").split("\f")
    result = subprocess.run(["pdftotext", "-enc", "UTF-8", file, "-"],
                            capture_output=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise ValueError(result.stderr.strip().split("\n")[-1] or "PDF extraction failed")
    content = result.stdout.removesuffix("\f")
    if index:
        cached.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=cached.parent, delete=False) as tmp:
            tmp.write(content.encode("utf-8"))
        Path(tmp.name).replace(cached)
    return content.split("\f")


def fetch(key, ident):
    """Download one explicitly versioned arXiv paper and verify its first page."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", key):
        raise SystemExit("Choose an alphanumeric paper key.")
    if not re.fullmatch(r"\d{4}\.\d{4,5}v[1-9]\d*", ident):
        raise SystemExit("Use a versioned arXiv identifier such as 1707.07252v2.")
    if any(p.stem.casefold() == key.casefold() for p in papers()):
        raise SystemExit(f"Key {key} already exists. Use a new key for another edition.")
    directory = CACHE / "papers"
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / (key + ".pdf")
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        pdf = Path(tmp) / "response"
        subprocess.run(["curl", "-fsSL", "--proto", "=https", "--max-time", "60",
                        "--max-filesize", "50000000", "-o", pdf,
                        f"https://export.arxiv.org/pdf/{ident}"], check=True)
        edition = ARXIV.search(pages(pdf)[0])
        if not edition or edition[1] != ident:
            raise SystemExit("Could not verify the requested arXiv version on page 1.")
        target.hardlink_to(pdf)
    lookup(stem=key, index=True)


def normalize(text):
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "")
    text = re.sub(r"(?<=[A-Za-z])-\s*\n(?=[a-z])", "", text)
    return " ".join(re.sub(r"[\x00-\x1f]", " ", text).split())


def lookup(stem=None, query=None, page=None, *, index=False):
    files = list(papers())
    if stem:
        files = [f for f in files if stem.casefold() in
                 (f.stem.casefold(), f.name.casefold(), str(f.relative_to(ROOT)).casefold())]
        if not files:
            raise SystemExit(f"Unknown paper {stem!r}. Run ./math papers for filenames.")
        if len(files) > 1:
            raise SystemExit("Several matches. Give the path relative to the project root.")
    if not files:
        print("No local papers yet. Add PDFs under papers/.")
    if query is not None and not normalize(query):
        raise SystemExit("Give a nonempty search phrase.")
    matches = readable = 0
    for file in files:
        rel = file.relative_to(ROOT)
        try:
            contents = pages(file, index=index)
        except (ValueError, OSError) as exc:
            if isinstance(exc, FileNotFoundError) and exc.filename == "pdftotext":
                raise
            if stem:
                raise SystemExit(f"{rel} unavailable ({exc})") from exc
            print(f"Skipped {rel} ({exc})", file=sys.stderr)
            continue
        readable += 1
        arxiv = ARXIV.search(contents[0])
        edition = "https://arxiv.org/abs/" + arxiv[1] if arxiv else "check edition"
        if page is not None:
            if not 1 <= page <= len(contents):
                raise SystemExit(f"Choose a physical page from 1 to {len(contents)}.")
            key = hashlib.sha256(str(rel).encode()).hexdigest()[:8]
            target = ROOT / ".math-cache/pages" / f"{file.stem}-{key}-p{page}"
            target.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["pdftoppm", "-scale-to", "1800", "-f", str(page),
                            "-l", str(page), "-singlefile", "-png", file, target], check=True)
            print(f"{rel} · {edition} · PDF page {page}\n{target}.png")
        elif query is None:
            warning = "" if any(p.strip() for p in contents) else " · no extractable text"
            print(f"{rel} · {edition} · {len(contents)} pages{warning}")
        else:
            term = re.compile(re.escape(normalize(query)), re.IGNORECASE)
            for number, content in enumerate(contents, 1):
                text = normalize(content)
                match = term.search(text)
                if match:
                    matches += 1
                    excerpt = text[max(0, match.start()-55):match.end()+100]
                    print(f"{rel} · {edition} · PDF p. {number}  {excerpt}")
    if query is not None:
        print(f"{matches} matching pages in {readable} readable PDFs searched.")
    elif page is None:
        print(f"{readable} readable PDFs, {len(files) - readable} skipped.")
