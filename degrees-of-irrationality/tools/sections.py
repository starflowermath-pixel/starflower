"""Build the section index from the order of inputs, TeX labels and LaTeX page numbers."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "tex"
BUILD = ROOT / "build" / "report"

GROUPS = {
    "realization": "Realization and functoriality",
    "products": "Products and symmetric powers of curves",
    "alb": "Trace, abelian varieties and stabilization",
    "lines": "Very general hypersurfaces",
    "special3": "Smooth hypersurfaces without a generality assumption",
    "ci": "Complete intersections",
    "jumps": "Families and specialization",
}


def render():
    inputs = re.findall(r"\\input\{([^}]+)\}", (TEX / "report.tex").read_text())
    chapters, labels = {}, {}
    for name in inputs:
        body = (TEX / (name + ".tex")).read_text()
        topic = re.search(r"\\topic\{(.+?)\}\\label\{(sec:[^}]+)\}", body)
        if not topic:
            continue
        chapters[name] = (topic[1], body)
        for label in re.findall(r"\\label\{([^}]+)\}", body):
            if label in labels:
                raise ValueError(f"Duplicate label {label} in {name} and {labels[label]}")
            labels[label] = name
    contents = (BUILD / "report.toc").read_text()
    toc = re.findall(r"\\contentsline\s*\{section\}\{\\numberline\s*\{(\d+)\}(.+?)\}\{(\d+)\}", contents)
    if len(toc) != len(chapters):
        raise ValueError("Check the section headings and rebuild the report.")
    numbers = {name: int(row[0]) for name, row in zip(chapters, toc)}
    starts = [int(row[2]) for row in toc]
    aux = (BUILD / "report.aux").read_text()
    starts.append(int(re.search(r"\\@abspage@last\{(\d+)\}", aux)[1]) + 1)
    result = [
        "# Report sections", "",
        "Open the [complete report](pdf/report.pdf) or follow a section title to its LaTeX file. "
        "Page numbers refer to the PDF. The last column links to other sections explicitly cited "
        "by label, including forward references. Some arguments also use unstated dependencies.", "",
        "The [entry point](tex/report.tex) sets the order. The opening pages contain "
        "[conventions](tex/opening.tex), the [guide and contents](tex/guide.tex) and the "
        "[updated quartic bound](tex/closing33.tex). See the [continuation notes](NEXT.md) "
        "for outstanding cases.",
    ]
    for i, (name, (title, body)) in enumerate(chapters.items()):
        if title != toc[i][1]:
            raise ValueError(f"Heading mismatch in {name}. Rebuild the report.")
        if name in GROUPS:
            result.extend(["", "## " + GROUPS[name], "",
                           "| § | PDF pages | Title and source | Refers to |", "| ---: | --- | --- | --- |"])
        refs = re.findall(r"\\(?:[Cc]ref|eqref|ref|pageref)\*?\{([^}]+)\}", body)
        linked = {labels[key.strip()] for group in refs for key in group.split(",") if key.strip() in labels}
        linked.discard(name)
        refs = ", ".join(f"[{numbers[k]}](tex/{k}.tex)" for k in sorted(linked, key=numbers.get))
        start, end = starts[i], starts[i + 1] - 1
        pages = str(start) if start == end else f"{start}–{end}"
        result.append(f"| {numbers[name]} | {pages} | [{title}](tex/{name}.tex) | {refs or '—'} |")
    result.extend(["", "Run `make index` after changing the section order, pagination, titles or cross-references."])
    return "\n".join(result) + "\n"


if __name__ == "__main__":
    print(render(), end="")
