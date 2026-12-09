# NAZA Bitcoin — Beyond the Key

**Engineering the post-quantum trust surface**  
Research & engineering edition · 9 December 2026

A 400-page, print-oriented technical monograph and engineering reference based on the recorded research agenda and the pinned NAZA Bitcoin research checkpoint. The edition combines 43 explanatory and laboratory chapters with 19 selected primary protocol/validation records, 12 annotated source listings and patches, a glossary, references and a final review checklist.

## Read and reproduce

- `NAZA_Bitcoin_Beyond_the_Key.pdf`: complete 400-page print edition, with bookmarks and linked contents.
- `book.html` and `book.css`: standalone HTML reading edition (keep the files together).
- `manuscript/`: editable Markdown organized into eleven parts.
- `references/`: source identities, original record and source-atlas inventories, page map and third-party notices.
- `build_book.py`, `requirements.txt`: layout source and Python dependencies.
- `SHA256SUMS`: integrity manifest for all edition files except the manifest itself.

To rebuild on a machine with Python 3, the WeasyPrint system dependencies, and the Lato, DejaVu Sans Mono and Liberation Serif fonts (or equivalent installed fonts):

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python build_book.py
sha256sum -c SHA256SUMS
```

Check the manifest before rebuilding. PDF layout, metadata and byte identity may differ on other systems or with different installed fonts; the manifest records the shipped edition, not a promise of bit-identical rebuilds. Review `book.css` for the exact font stacks.

## Source checkpoint and limitations

Native research branch: https://github.com/ornab74/bitcoin/tree/naza/native-regtest-32.1

Native commit: `a22dc05892696254e11f26cea24a0c50c28eeec7`

This is a private-regtest research edition, not an independently audited release or a production deployment. The book separates archived verification results, mathematical models, and unverified physical hypotheses. Existing Bitcoin spending is not made post-quantum by the transport or advisory layers. NAZA model outputs and randomized triggers do not establish key theft, grant spending authority, or validate speculative physical effects. The raw recording/transcript is not redistributed. Underlying third-party materials retain their respective notices and licenses.
