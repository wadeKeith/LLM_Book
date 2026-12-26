# Manuscript Acceptance Rubric

The manuscript is not considered publication-ready until every chapter passes these gates. The December 2026 revision has an internal technical check only. Full human proofing and independent approval remain outstanding.

## Chapter Gates

- Conceptual spine: the chapter has a precise problem statement, prerequisites, and relation to prior chapters.
- Mathematical rigor: notation is defined, equations are correct, tensor shapes are explicit where implementation depends on them.
- Implementation fidelity: code-oriented descriptions match equations and do not paste third-party code as prose.
- Empirical grounding: claims about performance, scaling, or behavior cite primary sources and describe evaluation limits.
- Systems realism: memory, FLOPs, bandwidth, latency, and throughput are addressed when relevant.
- Modernity: historical recipes are separated from recommended modern practice.
- Evaluation discipline: benchmark contamination, metric limits, judge-model bias, and negative examples are discussed.
- Safety and provenance: datasets, code, figures, models, and examples have citation/licensing/privacy status.
- Pedagogy: each chapter includes key terms and substantive exercises.

## Whole-Book Gates

- `latexmk -pdf book.tex` passes without undefined references.
- The required local toolchain is installed and can report versions: Python 3.10+, `latexmk`, `rg`, `pdfinfo`, `pdffonts`, `pdftotext`, `pdftoppm`, and `chktex`.
- Required Springer template files are present, duplicate `SNmono.cls` copies are identical, and release artifact ignore rules cover LaTeX side files, Python caches, SNmono side files, and desktop artifacts.
- Every citation key in chapter files exists in `book/references.bib`, and the bibliography has no unused entries, duplicate titles, duplicate locator URLs, malformed locator values, future or malformed publication-year values, future-dated or year-inconsistent arXiv locators, DOI resolver URLs stored in URL fields, undocumented insecure HTTP URLs, unprotected technical title capitalization, or missing required metadata.
- The release candidate passes `make manuscript-audit`, including toolchain, repository-hygiene, release-inventory, source-inventory, audit-script checks, makefile-consistency checks, root/chapter-structure, front-matter quality, abstract-quality, chapter-contract checks, heading-quality, TOC-review, chapter-coverage, edition-alignment, bilingual-coverage, bilingual-alignment, bilingual-print artifact checks, bilingual-print proofing checks, frontier-coverage, citation, cross-reference, table-quality, caption-quality, figure descriptions, SNmono policy, provenance-boundary checks for English-word and CJK-character long overlap, term-list consistency, back-matter quality, English prose-quality, Chinese prose-quality, duplicate-prose checks, paragraph-length checks, exercise-quality checks, reproducibility-record checks, source index-quality with required canonical topic paths, parent subentry groups, and repeated-entry budget plus rendered-index checks, reviewer-blocker, rendered PDF metadata, rendered PDF fonts, rendered PDF text-structure and source-leak checks, rendered PDF reference locators and rendered bibliography labels, rendered PDF outline, rendered PDF page integrity with expected blank-page and low-text page sets, rendered-page visual smoke, all-page low-resolution visual checks, visual-audit plan with rendered-text fingerprints, proofing-plan with rendered-text fingerprints, documentation consistency, ChkTeX triage/budget/focused checks, TeX log-quality budget checks, unresolved-marker, PDF build, and hard log/PDF-link/layout checks.
- The English controlling manuscript and Chinese readable edition keep a stable 17-chapter order, matching chapter titles, and required chapter-level topic anchors.
- Chinese readable edition coverage remains substantive under the current release framing: `make bilingual-coverage-check` verifies all 17 chapter pairs, per-chapter and whole-book Chinese-to-English coverage ratios, and documents that this is not a paragraph-for-paragraph full bilingual counterpart.
- The stricter paragraph-level bilingual print objective uses `make bilingual-print-plan`, `make bilingual-alignment-check`, `make bilingual-print-artifact-check` and `make bilingual-print-proofing-check`. Current alignment covers 1,487 units. This is not a fresh human proofread.
- The Chinese readable edition avoids ASCII citation/code sentence periods, spacing artifacts around Chinese punctuation, repeated Chinese punctuation, and ASCII punctuation immediately after Chinese text.
- The manuscript sources do not contain exact duplicate long prose paragraphs or sentences after TeX-aware normalization.
- Ordinary prose paragraphs stay under conservative English and Chinese readability-length thresholds after TeX-aware cleanup.
- English and Chinese exercise sections keep minimum prompt counts, conservative prompt-length floors, terminal punctuation, and duplicate-prompt hygiene.
- Bilingual reproducibility appendices retain a run-card contract for executable experiments, including code/data versions, tokenizer and chat-template state, model and optimization configuration, hardware/runtime, validation metrics, failure modes, and conclusions.
- TeX logs stay within documented Underfull hbox/vbox and badness-10000 log-quality budgets, while hard overfull-box and PDF-link warning classes remain at zero.
- No course slide wording, copied textbook prose, copied paper abstracts, or third-party code comments appear as English or Chinese manuscript prose.
- The local source-material inventory remains current enough to support provenance and coverage claims: `make source-inventory-check` must match `notes/source_inventory.md` against the surrounding source workspace, excluding the publication repository itself, and must list any oversize readable files that remain outside automated exact-overlap scanning.
- Every figure is original, generated, or permission-cleared, and every figure/table has a caption, a correctly prefixed label, and a manuscript-text reference in publication order. Tables use booktabs-style rules without vertical or old `\hline` rules, and each `tabular` retains enough data rows to be useful. Every English SNmono figure also has a plain-text `\Description` entry for Springer accessibility production, and the generated `DescriptionTexts.txt` production side file matches the source descriptions.
- The final PDF has a coherent title page, table of contents, navigable PDF outline, references, glossary, and appendix.
- The final PDFs have the expected title, author, subject, keywords, exact current page counts, current file-size ranges, no encryption, no JavaScript, no interactive form metadata, PDF 1.7 output, and letter page size.
- Full-manuscript human proofread tracking is explicit: `make proofing-plan-check` verifies that every rendered English and Chinese page is covered by a proofing batch, and Complete proofread status is only allowed when every batch is Reviewed.
- `make release-candidate` runs the full audit and final cleanup path; `make clean` followed by `make clean-check` leaves no ignored LaTeX side files, SNmono build side files, Python cache directories, or `.DS_Store` files in the release workspace.
- A GPT-5.5 professor-style review register finds no blocking P0/P1 issues; `make reviewer-check` verifies the register covers all 17 English chapters, records current comment-stripped source fingerprints for all 17 English chapters, and has no Open/Reopened P0/P1 blockers.
