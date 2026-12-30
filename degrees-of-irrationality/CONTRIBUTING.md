# Continuing the work

Choose a question from [NEXT.md](NEXT.md) or follow a proof through the [section index](SECTIONS.md). For each change, identify the result by its TeX label, record its exact hypotheses and say which step is proved, conditional or still missing. Specify whether the argument applies to every, general or very general member of the family. When two curves vary, check whether independent variation is required.

## Review a proof

1. Read the statement in the linked source file and the relevant definitions on page 2 of [the report](pdf/report.pdf). Use the index to follow cross-references. It records explicit citations, so check implicit assumptions in the prose too.
2. Check external inputs against the cited theorem and edition. The [reading guide](literature/README.md#reading-guide) gives references and versioned links. Record a page or theorem number when changing a claim.
3. Test the boundary cases, including equality in each numerical estimate. A counterexample should identify the first step it contradicts. For a partial argument, give a precise remaining lemma.
4. Put an exploratory approach in a separate note. For a change to the manuscript, edit the relevant `tex/` file, rebuild and explain what later results depend on the change. A successful build checks document structure. Mathematical review is a separate step.

## Reproduce the documents

All commands run from this project directory. Read the [build prerequisites](README.md#work-from-source) first.

| Command | Effect |
| --- | --- |
| `make` | Builds both current documents under `build/`. |
| `make check` | Compiles the active documents, checks unresolved references and local document links, and compares the section index with the build. |
| `make index` | Regenerates [SECTIONS.md](SECTIONS.md) from the chapter order, labels and LaTeX table of contents. Review the resulting diff. |
| `make history` | Rebuilds the two earlier entry points against the shared source chapters. |
| `make example` | Rebuilds the one-page arithmetic note with BibTeX. |
| `make compare` | Rebuilds all five documents and compares `pdftotext -layout` output with the supplied snapshots. Requires Poppler. |
| `make sage` and `make lean` | Run the [optional arithmetic checks](checks/README.md). |

Use `make compare` on the starting revision. Different TeX releases can change line breaks and pagination. Intentional changes to shared chapters will also change the rebuilt historical documents. The archived PDFs preserve the historical text. Run `make check` on revisions and keep the updated index with the sources. Avoid committing local builds, paper downloads or dependency caches.

## Check cited sources locally

The optional [paper lookup tool](tools/papers.py) uses Python 3.11+ and Poppler. Put PDFs you are entitled to use under `papers/`, which is ignored by Git. No papers are downloaded by the build. An explicit `fetch` requires curl and retrieves one versioned arXiv paper, checking the identifier on its first page.

```sh
python3 tools/papers.py list
python3 tools/papers.py fetch BCFS 1707.07252v2
python3 tools/papers.py find "Theorem 1.1" BCFS
python3 tools/papers.py page BCFS 2
```

Skip `fetch` if the paper is already available under that key. The page command writes a local PNG under `.math-cache/pages/`. Check the rendered formula when text extraction loses mathematical notation. Running `python3 tools/papers.py index` caches the text of the local collection.
