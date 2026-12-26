# Large Language and Generative Foundation Models

**Foundations, Systems, Alignment, and Applications**<br>大语言模型与生成式基础模型 · 基础、系统、对齐与应用

Cheng Yin · 尹诚　[Home 主页](https://yincheng429.cn/LLM_Book/)　[Figures&nbsp;选读](https://yincheng429.cn/LLM_Book/#figures)

## PDF downloads · 下载

| English<br>英文版 | Chinese<br>中文版 | Atlas<br>图表手册 |
| :---: | :---: | :---: |
| [<img src="assets/cover-en.png" alt="Read the English edition, 308 pages" width="225">](https://yincheng429.cn/LLM_Book/book/book.pdf) | [<img src="assets/cover-zh.png" alt="在线阅读中文版，319 页" width="225">](https://yincheng429.cn/LLM_Book/book/book_zh.pdf) | [<img src="assets/cover-atlas.png" alt="在线阅读中英图表对照手册，153 页" width="225">](https://yincheng429.cn/LLM_Book/book/atlas.pdf) |
| 308 pp. | 319 页 | 153 页 |
| **[GitHub](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/book.pdf "Download the English PDF")** | **[GitHub](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/book_zh.pdf "下载中文版 PDF")** | **[GitHub](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/atlas.pdf "下载中英图表对照手册 PDF")** |
| [OSF mirror](https://osf.io/download/krsw9/?revision=2 "English edition on OSF") | [OSF备用](https://osf.io/download/6a2ed98f5005b3c2fef35ef4/?revision=2 "中文版备用下载") | [OSF备用](https://osf.io/download/6b2f934966e1caf090714818/?revision=1 "图表手册备用下载") |

Click a cover to read online. Each OSF mirror serves the same PDF as GitHub.<br>点击封面可在线阅读。若 GitHub 下载较慢，可用同一列的 OSF 备用链接。

[Release v2026.12.26](https://github.com/wadeKeith/LLM_Book/releases/tag/v2026.12.26) · [LaTeX & Python 源码包](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/LLM_Book-sources-v2026.12.26.zip) · [SHA-256 校验清单](https://github.com/wadeKeith/LLM_Book/releases/download/v2026.12.26/SHA256SUMS.txt) · [OSF project](https://osf.io/m85qj/)

A printer manual changes one number. An assistant keeps giving the old answer. Follow the failure from training data and attention to retrieval, decoding and evaluation. Each chapter ends with exercises and links one problem to a worked solution.

同一份手册改了一个数字，助手为什么还在回答旧值？书中从分词、训练、推理一路追到检索与评测。每章都有练习，并附一道习题的解法。

The bilingual atlas pairs 84 figures and 50 tables from the 17 chapters, with page references to both editions. It also includes 17 practice cases from the Chinese edition.

中英图表对照手册把 134 组图表按章并排呈现，标出两版对应页码。中英文版各有 84 幅图，英文版有 50 张表，中文版每章另有一个实践案例和一张配表，共 67 张表。

### One manual, seven tokens · 从七个词元读到一次误判

[Try the live experiment](https://yincheng429.cn/LLM_Book/#manual) or run the [Python example](examples/manual.py) from the repository root with Python 3.10 or later. It uses only the standard library.

```bash
python3 examples/manual.py
```

Start at [atlas p. 15](https://yincheng429.cn/LLM_Book/book/atlas.pdf#page=15). Follow the fourth prediction through attention, the readout and a gradient update. The same hand-set decoder then faces a correction to the manual. [Page 98](https://yincheng429.cn/LLM_Book/book/atlas.pdf#page=98) adds an irrelevant number, and [page 151](https://yincheng429.cn/LLM_Book/book/atlas.pdf#page=151) swaps its position with the verified limit.

手册写着 30 页，公告更正为 20 页。如果提示里又出现一个无关页码 30，模型还知道该信谁吗？[在线试算](https://yincheng429.cn/LLM_Book/#manual)可以改动数字的顺序、权重和旋转角度。这个小模型的权重是为手算设计的，输出只用于验证推导。

### Where to start · 从这些例子开始

| Question | Chapter | Atlas PDF |
| --- | ---: | ---: |
| Can an attention weight of zero still leak information? · 权重已经置零，信息还会泄露吗？ | 3 | [22](https://yincheng429.cn/LLM_Book/book/atlas.pdf#page=22) |
| What does splitting a prefill change? · 工作量相同，怎样让用户少等八毫秒？ | 8 | [63](https://yincheng429.cn/LLM_Book/book/atlas.pdf#page=63) |
| Which cover hides the cube? · 末帧相同，机器人该怎样选？ | 15 | [127–132](https://yincheng429.cn/LLM_Book/book/atlas.pdf#page=127) |
| Can two averages agree despite poor calibration? · 置信度和正确率均值相同就够了吗？ | 16 | [139](https://yincheng429.cn/LLM_Book/book/atlas.pdf#page=139) |

[Chapter 15](book/chapters/ch15_multimodal_llms.tex) examines how [DeepThinkVLA](https://proceedings.colm.cc/paper_files/paper/2026/hash/9154c470923943f6268a7a9f961f8d66-Abstract-Conference.html) combines causal reasoning with parallel action prediction and how [SimpleMemVLA](https://arxiv.org/abs/2609.05533v2) uses a timestamped video history. The figures distinguish reported RoboMME results from a constructed cue-hiding example and a scheduling calculation.

第 15 章把推理词元、动作位置和视觉历史放在同一个机器人任务里看。图 15.7 按 SimpleMemVLA 论文报告的数值重绘。遮挡示例与调度时间均用于讲解。

## Build and edit

The English manuscript uses `book/book.tex` and the bundled SNmono class. Compile the Chinese readable edition from `book/book_zh.tex` using XeLaTeX. The 84 diagrams and three cover designs share [editable TikZ source](book/illustrations.tex). The chapters contain the tables and [references.bib](book/references.bib) holds the citations.

```bash
make all       # English and Chinese manuscripts, plus PDF checks
make atlas     # Resolve each panel against the compiled editions
make previews  # Refresh the three covers and eight web illustrations
```

For Overleaf, select the English or Chinese root and the matching engine. To compile the atlas independently, run `make atlas` locally and include its generated `book/atlas-pages.tex` alongside [atlas.tex](book/atlas.tex) and [illustrations.tex](book/illustrations.tex). The generator reads captions, tables, chapter examples and page numbers from the two books. A changed page layout also calls for a visual check of the four website crops in the Makefile.

## Citation and archive · 引用与存档

Cheng Yin (2026). *Large Language and Generative Foundation Models: Foundations, Systems, Alignment, and Applications*. December 26 edition, v2026.12.26. Zenodo.

[DOI 10.5281/zenodo.25653387](https://doi.org/10.5281/zenodo.25653387) · [Zenodo · All versions](https://doi.org/10.5281/zenodo.20691215) · [BibTeX](https://yincheng429.cn/LLM_Book/#citation) · [CITATION.cff](CITATION.cff) · [Rights and reuse](RIGHTS.md)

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

The [June 2026 release](https://github.com/wadeKeith/LLM_Book/releases/tag/v2026.06.14) and [its DOI](https://doi.org/10.5281/zenodo.20691216) remain available for citations to the earlier edition.

引用六月版时，请使用该版的独立 DOI。

## Editorial checks

Use `make manuscript-audit` for the complete check. The source comparison requires the separate local reference collection at `../LLM-learn/Reference` or a path supplied in `SOURCE_ROOT`. Building the books only requires the local toolchain.

<details>
<summary>Rebuild, validate and inspect individual checks</summary>

`make release-candidate` runs the manuscript checks, `make clean` and `make clean-check`, then verifies the release workspace. `make publication-readiness` checks the release specified in [the publication handoff](notes/publication_handoff.md).

The bibliography checks cover publication-year fields, arXiv identifiers, DOI resolver URLs and undocumented insecure HTTP URLs. The rendered PDF reference check inspects the rendered bibliography. The source-leak check looks for unresolved commands. PDF checks enforce each exact current page count, current file-size range, blank-page set, low-text page set and English figure descriptions in `DescriptionTexts.txt`.

The all-page check `make visual-full-check` renders both books at 72 dpi. `make visual-audit` writes 627 PNG files at 130 dpi, including 19 expected blank visual pages. The [inspection plan](notes/visual_audit.md) gives the page ranges. `make proofing-plan-check` checks the plan for a full human proofread. The automated review does not sign off those pages.

The [alignment manifest](notes/bilingual_alignment_manifest.md) has 1487 source units, 1487 manifest rows, 1487 aligned units, 0 proofed units, 0 open units and 0 manifest errors. `make bilingual-print-plan` summarizes the coverage. `make bilingual-print-artifact-check` builds the separate 777-page proofing draft. See the [proofing log](notes/bilingual_print_proofing_log.md) for batch assignments.

### Individual targets

```bash
make toolchain-check
make repo-hygiene-check
make release-inventory-check
make source-inventory-check
make audit-script-check
make makefile-consistency-check
make citation-check
make structure-check
make frontmatter-quality-check
make abstract-quality-check
make chapter-contract-check
make heading-quality-check
make toc-review-check
make coverage-check
make edition-alignment-check
make bilingual-coverage-check
make bilingual-alignment-check
make bilingual-print-artifact-check
make bilingual-print-proofing-check
make frontier-coverage-check
make crossref-check
make table-quality-check
make caption-quality-check
make figure-description-check
make snmono-policy-check
make provenance-check
make term-check
make backmatter-quality-check
make prose-quality-check
make chinese-prose-quality-check
make duplicate-prose-check
make paragraph-length-check
make exercise-quality-check
make reproducibility-check
make placeholder-check
make chktex-triage-check
make chktex-budget-check
make chktex-focused-check
make log-quality-check
make index-check
make reviewer-check
make pdf-metadata-check
make pdf-font-check
make pdf-text-check
make pdf-reference-check
make pdf-outline-check
make pdf-page-integrity-check
make visual-smoke-check
make visual-full-check
make visual-audit-plan-check
make proofing-plan-check
make documentation-check
make chktex-review
```

The [acceptance rubric](notes/manuscript_acceptance_rubric.md), [reference audit](notes/reference_audit.md), [quality report](notes/publication_quality_audit.md) and [style guide](notes/style_guide.md) describe the review criteria and scope.

</details>
