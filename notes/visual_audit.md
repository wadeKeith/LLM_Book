# Visual audit

2026-12-26

The two editions use shared vector diagrams. English and Chinese labels, all table cell text and every caption remain editable. Compare both languages at final text width. Check column boundaries, role markers, the order of probabilities, access masks and the meaning of each arrow.

## Inspection sequence

- `make visual-smoke-check` renders a sample of 16 English and 18 Chinese pages.
- `make visual-full-check` performs the all-page inspection at 72 dpi.
- `make visual-audit` produces 608 PNG images at 130 dpi. The directory defaults to `/tmp/llm_book_visual_audit`. Set `VISUAL_AUDIT_DIR` to an empty working directory to keep separate proofs.

| Edition | Physical pages | File prefix | Pages |
| --- | --- | --- | ---: |
| English | `1--298` | `en_pages` | 298 |
| Chinese | `1--310` | `zh_pages` | 310 |

The 2 visual-audit page ranges cover 608 visual-audit PNGs, including 18 expected blank visual pages. English pages 2, 4, 6, 16, 18, 28, 40, 42, 54, 66, 114, 130, 132, 144, 158, 172, 244, and 280 are the intentional blank versos. The Chinese edition has no blank page. The first cover in each language uses an illustrative motif and contributes no data to a figure. The separate 143-page atlas groups 78 diagrams and 46 tables in both languages, followed within each chapter by a Chinese practice case. Its pages are checked separately from the two manuscripts.

## Current Rendered Text Fingerprints

- English PDF text SHA-256: `eb7a5b290f5b77ec81663df6c946c6753cbffe17e24b967716ea8476d5a23b5e`.
- Chinese PDF text SHA-256: `293468e4b5a0a905e0b432bf45a3a86d531a36e2310ca60b9d46d59c8fb9ddfd`.

The verification uses `pdftotext -layout`. See the human reading plan separately. Matching text does not by itself certify the visual layout.

## Audit comparison hashes

- English visual-audit text SHA-256: eb7a5b290f5b77ec81663df6c946c6753cbffe17e24b967716ea8476d5a23b5e
- Chinese visual-audit text SHA-256: 293468e4b5a0a905e0b432bf45a3a86d531a36e2310ca60b9d46d59c8fb9ddfd
