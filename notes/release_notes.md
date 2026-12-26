# Release notes

Version: 2026.12.26
Date: 2026-12-26

Large Language and Generative Foundation Models: Foundations, Systems, Alignment, and Applications

Author: Cheng Yin

[Permanent GitHub release link](https://github.com/wadeKeith/LLM_Book/releases/tag/v2026.12.26)

## Files and verification

The publication includes the three PDFs as built from manuscript commit `31b04b9c2ac922018ff1f169d1eb6db8cfa83a34`. The source bundle includes an independently compilable atlas. Verify the downloaded files with `shasum -a 256 -c SHA256SUMS.txt`.

```text
78b261f4d7e85051987b564553039ae9fc7af824304fd84b86323120d42dc95b  book/book.pdf
9c352b089b2d38815d9674dcc15199dc9c4a12ece48268ecbdfeb4aeb92a5e01  book/book_zh.pdf
fe03ea20a37820694531f22f8beefa84c2e9a885738055a5125c79701d63d918  book/atlas.pdf
6ddacb0f8e168f46ed59af19e4102060b30d9e88033052a0c09ca67fb1dec522  LLM_Book-sources-v2026.12.26.zip
```

The manuscript audit covers 52 dependencies, including 301 cited works. All three PDFs were rebuilt and compared page by page. The source bundle passed 157 checks. This record describes technical validation. Independent editorial sign-off is tracked separately in `notes/proofing_plan.md`.

Publication handoff: `notes/publication_handoff.md`

## GitHub Release Body

## Large Language and Generative Foundation Models

Cheng Yin · December 26, 2026 · v2026.12.26

This edition follows a seven-token example from attention and training through retrieval, preferences and evaluation. The two books share 84 vector figures and 50 tables. The Chinese edition adds 17 practice cases. Chapter 15 covers embodied reasoning and video memory, including DeepThinkVLA and SimpleMemVLA.

| Edition | Pages | PDF |
| --- | ---: | --- |
| English | 308 | [book.pdf](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/book.pdf) |
| 中文版 | 319 | [book_zh.pdf](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/book_zh.pdf) |
| Visual atlas · 中英图表对照手册 | 153 | [atlas.pdf](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/atlas.pdf) |

[Project page / 书籍主页](https://yincheng429.cn/LLM_Book/) · [Interactive example / 在线实验](https://yincheng429.cn/LLM_Book/#manual) · [LaTeX and Python sources / 源码](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/LLM_Book-sources-v2026.12.26.zip) · [Checksums](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/SHA256SUMS.txt)

The source bundle includes the generated atlas body, the standard-library Python example and the numerical checks. The GitHub source archives contain the complete repository at the release tag.

[DOI 10.5281/zenodo.25653387](https://doi.org/10.5281/zenodo.25653387) · [Zenodo · All versions](https://doi.org/10.5281/zenodo.20691215) · [OSF project](https://osf.io/m85qj/) · [Rights and reuse](https://github.com/wadeKeith/LLM_Book/blob/v2026.12.26/RIGHTS.md)

## Citation · 引用

```bibtex
@book{yin2026large,
  author    = {Yin, Cheng},
  title     = {Large Language and Generative Foundation Models:
               Foundations, Systems, Alignment, and Applications},
  year      = {2026},
  publisher = {Zenodo},
  edition   = {December 2026},
  note      = {Version v2026.12.26},
  doi       = {10.5281/zenodo.25653387},
  url       = {https://github.com/wadeKeith/LLM_Book/releases/tag/v2026.12.26}
}
```
