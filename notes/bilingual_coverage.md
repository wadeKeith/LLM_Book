# Bilingual Coverage Audit

2026-12-26

The Chinese readable edition shares the 17 chapter sequence, mathematical notation, 84 diagrams and 50 core tables of the English manuscript. Each chapter adds one practical investigation, a localized table and four questions. The reading editions are therefore not paragraph-for-paragraph copies. The separate proofing manifest follows the English units.

## Chapter coverage

Run `make bilingual-coverage-check` to refresh these counts. The English count is the script's body-word measure. The Chinese count includes chapter text and practice material. A separate prose check uses a different denominator.

The measurement covers 17 bilingual chapter pairs, 65675 English controlling body words and 163768 Chinese readable Han characters. It reports a 2.31 minimum Chinese-to-English coverage ratio, a 2.49 total Chinese-to-English coverage ratio and 0 chapters below coverage floor.

The script calls the smallest ratio the `weakest bilingual chapter: 05 ratio 2.311; LLaMA-Class Architectures / LLaMA 类架构`. This is a length comparison, not a judgment of translation quality.

| Chapter | English body words | Chinese Han characters | Ratio |
| --- | ---: | ---: | ---: |
| 01 | 2219 | 5675 | 2.557 |
| 02 | 3066 | 8038 | 2.622 |
| 03 | 2771 | 6499 | 2.345 |
| 04 | 2920 | 7213 | 2.470 |
| 05 | 3823 | 8835 | 2.311 |
| 06 | 3597 | 9267 | 2.576 |
| 07 | 5799 | 14780 | 2.549 |
| 08 | 4604 | 10914 | 2.371 |
| 09 | 3371 | 8636 | 2.562 |
| 10 | 3278 | 8674 | 2.646 |
| 11 | 3190 | 7940 | 2.489 |
| 12 | 3986 | 10045 | 2.520 |
| 13 | 5730 | 13964 | 2.437 |
| 14 | 3635 | 8772 | 2.413 |
| 15 | 6226 | 15158 | 2.435 |
| 16 | 4607 | 11777 | 2.556 |
| 17 | 2853 | 7581 | 2.657 |

## Alignment status

The report from `make bilingual-alignment-check` contains 1487 source units, 1487 manifest rows, 1487 aligned units, 0 proofed units, 0 open units and 0 manifest errors. Human proofing is tracked in `notes/bilingual_print_proofing_log.md` and remains pending.
