# The Boundary of a Proof
### P versus NP: a 400-page critical research compendium

This edition is based on the public proof-audit repository
[ornab74/p-vs-np](https://github.com/ornab74/p-vs-np), at **source commit**
[`42befe94e40f134829c2b6f2cdfdfc343565ce67`](https://github.com/ornab74/p-vs-np/commit/42befe94e40f134829c2b6f2cdfdfc343565ce67).

**This is a research compendium, not a proof that P equals NP or that P differs
from NP.** It records complete original research notes, corrected reductions,
restricted-model theorems, counterexamples to invalid proposed bridges,
finite verifiers, and the remaining open proof obligations.

## Read the book

- **[The Boundary of a Proof - 400-page edition (PDF)](The_Boundary_of_a_Proof_400_Pages.pdf)**.
- [Source-to-page map and build manifest](edition-manifest.json).
- [Theorem ledger](source/THEOREM_LEDGER.md).
- [Current status](source/CURRENT_STATUS.md).
- [Complete source notes](source/) and [executable verifiers](source/tools/).
- [Archived verifier evidence](source/verification/).

The PDF is a **critical archival/source edition**: 20 authored front-matter
pages introduce the problem, mathematical methods, proof obligations and
research conclusions; the remaining 380 pages preserve all substantive source
notes and a maximal curated set of complete Python verifier listings, with soft wrapping for an 8.5-by-11-inch academic print
layout. It is a scholarly compendium and reproducible technical reader, not a
claim that 400 pages of wholly new prose were written from scratch.

A 400-page count is checked programmatically, and the builder refuses to
truncate source text to meet that count. If a source snapshot does not fit
legibly at the defined type scales, the build fails. The complete Python code collection, including listings not printed in the
PDF, is published in source/tools/. The manifest names any omitted code
listings; they are not omitted from the GitHub source archive. Original source file
bytes are retained unmodified under `source/`; the printed edition adds
pagination and line wrapping, not silent mathematical corrections.

## Contents

The source edition is organized into:

1. **Research program and theorem status** - introductions, current status,
   proof audit and canonical theorem ledger.
2. **Formal language and witness reductions** - layered language, corrected
   same-length witness extraction, positive-width hash hardness.
3. **Audits and limitations** - influence identities and black-box
   counterexamples.
4. **Restricted lower bounds** - few-NOT, orientation and certificate models.
5. **Local oracles and distributions** - locality, robustness, guard
   constructions, colorings and rectangle covers.
6. **KW protocols and reachability** - the defect framework, its refutation,
   exact reachability compiler, matching-prefix and gluing bounds.
7. **Approximation and cleanup** - fixing local oracles, repair,
   entropy/profile constraints and symmetry.
8. **Executable implementations** - complete reference verifiers and
   counterexample checks.

The PDF's internal bookmarks and four-page contents list identify the start
folio for each source chapter. Every chapter is linked to a SHA-256 source
record in `edition-manifest.json`.

## Build and test

Python 3.10+ and dependency installation:

```bash
python -m pip install reportlab pypdf
python p-vs-np-research-book/build_book.py
python p-vs-np-research-book/source/tools/run_verifiers.py
```

Run from the repository root; the builder uses its own absolute directory.
The output path defaults to
`p-vs-np-research-book/The_Boundary_of_a_Proof_400_Pages.pdf`.

The dedicated [GitHub Actions workflow](../.github/workflows/build-p-vs-np-book.yml)
builds the PDF on updates to this directory, checks that it has **exactly
400 pages**, uploads the generated edition as a workflow artifact and,
when write permission is available, commits the PDF and manifest to the
repository. Rebuilding may change PDF metadata across tool versions, but the
source snapshot and logical page plan are explicitly recorded.

## Mathematical and publication status

The source research branch has finite verifiers, but neither a 100% pass
rate nor the creation of a 400-page book supplies an unrestricted circuit
lower bound. The central step - converting an arbitrary polynomial-size
Boolean circuit for the relevant hard function into a small robust
representation satisfying a known monotone lower bound - remains open.
The generic deterministic reached-path KW defect bridge was **refuted** by
a universal zero-defect wrapper; see
[source/ZERO_KW_DEFECT_SCAN_BARRIER.md](source/ZERO_KW_DEFECT_SCAN_BARRIER.md).

The snapshot preserves historical claims even where superseded; always
consult the latest theorem ledger for the current status. The source
research was not independently peer reviewed as part of this publication.

## Attribution and rights

Research content and code are mirrored from `ornab74/p-vs-np` at the
specified commit. The source repository includes the [GNU GPL v3 license](source/LICENSE).
This critical edition preserves provenance and includes that license.
The reader-facing editorial framework and layout script are new compilation
material. No personal authorship beyond repository provenance is inferred.

**Generated for the `ornab74/books` research library, December 2026.**
