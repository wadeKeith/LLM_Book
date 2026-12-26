# Visual audit

2026-12-26

The two editions use shared vector diagrams. English and Chinese labels, all table cell text and every caption remain editable. Compare both languages at final text width. Check column boundaries, role markers, the order of probabilities, access masks and the meaning of each arrow.

## Inspection sequence

- `make visual-smoke-check` renders a sample of 16 English and 18 Chinese pages.
- `make visual-full-check` performs the all-page inspection at 72 dpi.
- `make visual-audit` produces 627 PNG images at 130 dpi. The directory defaults to `/tmp/llm_book_visual_audit`. Set `VISUAL_AUDIT_DIR` to an empty working directory to keep separate proofs.

| Edition | Physical pages | File prefix | Pages |
| --- | --- | --- | ---: |
| English | `1--308` | `en_pages` | 308 |
| Chinese | `1--319` | `zh_pages` | 319 |

The 2 visual-audit page ranges cover 627 visual-audit PNGs, including 19 expected blank visual pages. English pages 2, 4, 6, 16, 18, 28, 42, 114, 132, 144, 158, 170, 172, 188, 210, 226, 270, 282, and 290 are the intentional blank versos. The Chinese edition has no blank page. The first cover in each language uses an illustrative motif and contributes no data to a figure. The separate 153-page atlas groups 84 diagrams and 50 tables in both languages, followed within each chapter by a Chinese practice case. Its pages are checked separately from the two manuscripts.

## Current Rendered Text Fingerprints

- English PDF text SHA-256: `8a2c46d3c4f7eab7530669775fa3b223563ea68cbe46aaf145356c200d415c78`.
- Chinese PDF text SHA-256: `87a277659111e59aa497df1d127bf319d8426687a54c7067d038d451241be510`.

The verification uses `pdftotext -layout`. See the human reading plan separately. Matching text does not by itself certify the visual layout.

## Audit comparison hashes

- English visual-audit text SHA-256: 8a2c46d3c4f7eab7530669775fa3b223563ea68cbe46aaf145356c200d415c78
- Chinese visual-audit text SHA-256: 87a277659111e59aa497df1d127bf319d8426687a54c7067d038d451241be510
