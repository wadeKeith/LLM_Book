# Visual audit

2026-12-25

The two editions use shared vector diagrams. English and Chinese labels, all table cell text and every caption remain editable. Compare both languages at final text width. Check column boundaries, role markers, the order of probabilities, access masks and the meaning of each arrow.

## Inspection sequence

- `make visual-smoke-check` renders a sample of 16 English and 18 Chinese pages.
- `make visual-full-check` performs the all-page inspection at 72 dpi.
- `make visual-audit` produces 543 PNG images at 130 dpi. The directory defaults to `/tmp/llm_book_visual_audit`. Set `VISUAL_AUDIT_DIR` to an empty working directory to keep separate proofs.

| Edition | Physical pages | File prefix | Pages |
| --- | --- | --- | ---: |
| English | `1--264` | `en_pages` | 264 |
| Chinese | `1--279` | `zh_pages` | 279 |

The 2 visual-audit page ranges cover 543 visual-audit PNGs, including 15 expected blank visual pages. English pages 2, 4, 6, 16, 18, 26, 38, 48, 100, 116, 138, 150, 194, 238, and 246 are the intentional blank versos. The Chinese edition has no blank page. The first cover in each language uses an illustrative motif and contributes no data to a figure.

## Current Rendered Text Fingerprints

- English PDF text SHA-256: `0328e10475c426a21aa472dd285645bb0d0316a9c38df7774033abe46b948305`.
- Chinese PDF text SHA-256: `51f5558a53d2c8e29295040c15d6919afc5641ccd08a98598beb6f328155ad61`.

The verification uses `pdftotext -layout`. See the human reading plan separately. Matching text does not by itself certify the visual layout.

## Audit comparison hashes

- English visual-audit text SHA-256: 0328e10475c426a21aa472dd285645bb0d0316a9c38df7774033abe46b948305
- Chinese visual-audit text SHA-256: 51f5558a53d2c8e29295040c15d6919afc5641ccd08a98598beb6f328155ad61
