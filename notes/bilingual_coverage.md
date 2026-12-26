# Bilingual Coverage Audit

2026-12-25

The Chinese readable edition shares the 17 chapter sequence, mathematical notation, 34 diagrams and 26 core tables of the English manuscript. Each chapter adds one practical investigation, a localized table and four questions. The reading editions are therefore not paragraph-for-paragraph copies. The separate proofing manifest follows the English units.

## Chapter coverage

Run `make bilingual-coverage-check` to refresh these counts. The English count is the script's body-word measure. The Chinese count includes chapter text and practice material. A separate prose check uses a different denominator.

The measurement covers 17 bilingual chapter pairs, 59856 English controlling body words and 152845 Chinese readable Han characters. It reports a 2.36 minimum Chinese-to-English coverage ratio, a 2.55 total Chinese-to-English coverage ratio and 0 chapters below coverage floor.

The script calls the smallest ratio the `weakest bilingual chapter: 05 ratio 2.360; LLaMA-Class Architectures / LLaMA 类架构`. This is a length comparison, not a judgment of translation quality.

| Chapter | English body words | Chinese Han characters | Ratio |
| --- | ---: | ---: | ---: |
| 01 | 1988 | 5160 | 2.596 |
| 02 | 2745 | 7420 | 2.703 |
| 03 | 2305 | 5782 | 2.508 |
| 04 | 2625 | 6744 | 2.569 |
| 05 | 3539 | 8352 | 2.360 |
| 06 | 3419 | 9010 | 2.635 |
| 07 | 5515 | 14611 | 2.649 |
| 08 | 4171 | 10155 | 2.435 |
| 09 | 3172 | 8228 | 2.594 |
| 10 | 3143 | 8346 | 2.655 |
| 11 | 3165 | 7818 | 2.470 |
| 12 | 3443 | 8970 | 2.605 |
| 13 | 5377 | 13154 | 2.446 |
| 14 | 3327 | 8288 | 2.491 |
| 15 | 5201 | 12990 | 2.498 |
| 16 | 4315 | 11072 | 2.566 |
| 17 | 2406 | 6745 | 2.803 |

## Alignment status

The report from `make bilingual-alignment-check` contains 1289 source units, 1289 manifest rows, 1289 aligned units, 0 proofed units, 0 open units and 0 manifest errors. Human proofing is tracked in `notes/bilingual_print_proofing_log.md` and remains pending.
