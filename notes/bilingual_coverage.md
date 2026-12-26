# Bilingual Coverage Audit

2026-12-26

The Chinese readable edition shares the 17 chapter sequence, mathematical notation, 78 diagrams and 46 core tables of the English manuscript. Each chapter adds one practical investigation, a localized table and four questions. The reading editions are therefore not paragraph-for-paragraph copies. The separate proofing manifest follows the English units.

## Chapter coverage

Run `make bilingual-coverage-check` to refresh these counts. The English count is the script's body-word measure. The Chinese count includes chapter text and practice material. A separate prose check uses a different denominator.

The measurement covers 17 bilingual chapter pairs, 63694 English controlling body words and 161631 Chinese readable Han characters. It reports a 2.36 minimum Chinese-to-English coverage ratio, a 2.54 total Chinese-to-English coverage ratio and 0 chapters below coverage floor.

The script calls the smallest ratio the `weakest bilingual chapter: 05 ratio 2.361; LLaMA-Class Architectures / LLaMA 类架构`. This is a length comparison, not a judgment of translation quality.

| Chapter | English body words | Chinese Han characters | Ratio |
| --- | ---: | ---: | ---: |
| 01 | 2155 | 5548 | 2.574 |
| 02 | 2900 | 7773 | 2.680 |
| 03 | 2517 | 6256 | 2.485 |
| 04 | 2786 | 7081 | 2.542 |
| 05 | 3743 | 8839 | 2.361 |
| 06 | 3573 | 9374 | 2.624 |
| 07 | 5729 | 15118 | 2.639 |
| 08 | 4382 | 10603 | 2.420 |
| 09 | 3316 | 8586 | 2.589 |
| 10 | 3286 | 8715 | 2.652 |
| 11 | 3366 | 8298 | 2.465 |
| 12 | 3690 | 9593 | 2.600 |
| 13 | 5563 | 13638 | 2.452 |
| 14 | 3493 | 8670 | 2.482 |
| 15 | 6006 | 14698 | 2.447 |
| 16 | 4563 | 11623 | 2.547 |
| 17 | 2626 | 7218 | 2.749 |

## Alignment status

The report from `make bilingual-alignment-check` contains 1421 source units, 1421 manifest rows, 1421 aligned units, 0 proofed units, 0 open units and 0 manifest errors. Human proofing is tracked in `notes/bilingual_print_proofing_log.md` and remains pending.
