# Provenance Register

This register tracks source classes for the current manuscript. The current publication candidate does not reproduce third-party slides, video transcripts, dataset rows, model outputs, code listings, or external figures.

| Source class | Current use | Publication action |
| --- | --- | --- |
| Local course slides | Topic coverage only | No wording or figures copied |
| Local video files | Filename coverage only | No transcript-level claims or copied media |
| Local code repositories | Exercise inspiration | No code listings copied into prose |
| Local PDFs of papers | Citation and technical grounding | Primary public sources cited in bibliography |
| Local datasets/checkpoints | Coverage signal only | No dataset rows, checkpoints, or generated samples included |
| Web research papers | Primary citations | Use arXiv, ACL Anthology, NeurIPS, official technical reports |
| Generated diagrams/tables | Manuscript content | Keep source in LaTeX where possible |

## Current Rule

The book may describe concepts represented in the source repository, but final prose is original and citation-backed. Any future addition of external figures, code listings, dataset examples, screenshots, or model outputs must receive a separate license and privacy review before it is included.

## December revision

The manuscript received language editing with the requested model, `gemini-4-carbon`. The service reported `gemini-4-carbon-ais`. Suggestion review included numerical checks and corrections to technical claims. Original TikZ diagrams and illustrative examples remain in source form. The book and its build require no API access. Editing logs and service credentials are outside the release package.

## Automated Guard

The `make provenance-check` target checks 18-word exact English overlap and 60-Han-character exact CJK overlap against the local reference collection. The overlap check covered 25 manuscript TeX files and 23815 external text or code files. It compared 68,084 manuscript 18-word shingles and 157,790 manuscript 60-Han-character shingles and reported 0 long exact source-overlap hits. The inventory excludes ten oversized files. PDFs, video, rights clearance and paraphrase similarity remain outside the exact-text comparison.

The file census in `notes/source_inventory.md` is checked with `make source-inventory-check`. Seven saved HTML viewer pages use notebook suffixes. The scan reads their text and still rejects invalid notebook JSON that is not a viewer page.

The `make release-inventory-check` target verifies the separate inventory of files in the publication repository.
