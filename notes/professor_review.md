# Professor Review Register

2026-12-26

## Review Basis

This is the editor's technical re-evaluation of the revised manuscript, performed by Codex. It records the specific checks below and does not represent an independent professor's endorsement, a fresh GPT-5.5 review or a full human proofread. The previous register, including its older fingerprints, is retained in Git at `23b9dd8:notes/professor_review.md`. Independent editorial approval remains outstanding.

The primary text is `book/book.tex`. The Chinese readable edition in `book/book_zh.tex` contains additional practical material and is not a paragraph-for-paragraph translation. The tests include calculations on specified inputs, figure and table reading, source and citation checks, and bidirectional navigation between selected exercises and solutions. `make manuscript-audit` checks the recorded state. `make visual-audit` renders the pages. Neither substitutes for author approval.

### Checks on the added illustrations

The December 26 pass paired the new diagrams and tables by label across the two editions. It checked the following reference calculations and interpretation boundaries in addition to the chapter matrix.

- Chapters 1–3. A two-step branch with probability 0.60 followed by 0.50 has mass 0.30. The example distinguishes it from the conditional probability. Recomputed document and byte denominators, tensor element counts, the online softmax rescaling, and the result 9/7 when masking comes too late.
- Chapters 4–6. Verified the shifted targets, temperature odds, gate signs, rotary periods, twelve expert assignments, 177,209,344 projection weights and a change in evaluation mixture that reverses the aggregate conclusion.
- Chapters 7–9. Checked the four-worker state totals, ring send volumes, three service schedules, per-request reservation floors, rounding error, truncation boundaries and the distinct 48/60 and 48/100 yields.
- Chapters 10–12. Recomputed a rank-one product, rank-eight factor sizes, domain-mixture crossing, retrieval coverage and the serial and parallel elapsed times. Checked the split between record lifetime, validity and authorization.
- Chapters 13–14. Checked clipping at both advantage signs, the probability slope at zero, order reversal counts, candidate selection, shared-prefix work and the example where greater coverage lowers selected accuracy.
- Chapter 15. Compared the DeepThinkVLA visibility diagram with the causal reasoning and parallel action stages. Checked the SimpleMemVLA video history and subtask interface, the reported 56.8 percentage-point gap, and the 90 ms and 210 ms scheduling examples. The timing examples and occluded-cube illustration are constructed. This check did not run robot experiments.
- Chapters 16–17. Recomputed the three tie conventions, calibration gaps, policy-row denominators, throughput interaction and the best discrete policy under the specified cost limit.

The final PDF check matched 68 exercise and solution destinations, including return links to the first line of the exercise in English Chapter 5 and Chinese Chapter 15. In the atlas, all 18 contents entries, 141 plate bookmarks and 141 links back to the contents resolve to their intended pages.

## Current Chapter Source Fingerprints

The digests cover the current English chapter sources after stripping comments. Each record below corresponds to the technical review in the table that follows.

| Chapter file | Comment-stripped source SHA-256 |
| --- | --- |
| book/chapters/ch01_what_makes_language_models_large.tex | `96513967e5d1194add08020afb5f76bfa530cad68088e4b05f6adc6261c1619a` |
| book/chapters/ch02_tokens_corpora_training_signals.tex | `a59d96a6eccc078ace7ad8bf5f395a301860f1dad7fab179900a2405c7421c30` |
| book/chapters/ch03_transformer_mechanics.tex | `3403d2da01121c52cd53b8f0c6839dec15b7e04948ab0957eb6c54d2695dfcd4` |
| book/chapters/ch04_from_transformer_to_gpt.tex | `a5fb2e71500873a954285e52f95c826ade6b6334e7d9e77fc52a18e14274ee3d` |
| book/chapters/ch05_llama_class_architectures.tex | `a1e0e56693ebe930725c9d17474b93f0d82d9eabfd5c04b613049587bfeb190b` |
| book/chapters/ch06_optimization_pretraining.tex | `cdb114ec7b1477dec25a26b11317ee92e44f57b5a094a7a8fa2ff1836c1246ed` |
| book/chapters/ch07_distributed_training_systems.tex | `fd90fc44574797288f6059a8edeb09bd22f29a66329bae7c449e8e5be28d229e` |
| book/chapters/ch08_inference_serving.tex | `fdc0cc826ae026abf0c034536e69af111287e4abdfec64a0a5293ce88785fbb8` |
| book/chapters/ch09_supervised_instruction_tuning.tex | `3ccbc5a3b9b8bc13ff371bdf94e3a904ec32f3f2f247edd81aafb70dc4d539c1` |
| book/chapters/ch10_parameter_efficient_adaptation.tex | `d4a94df2dc8ddea021ac0f563f1bc443b6557a38cca851a5edceb971042d4c38` |
| book/chapters/ch11_domain_language_adaptation.tex | `45fd355cf60687a1651cf6f4852222f4c53600a5ea3fed6553dfd78711f0ad26` |
| book/chapters/ch12_retrieval_tools_agents.tex | `19fa2b0d78dc69231d15cadfd0304fc7bc7c89ca8e2376e38c6c551bccf74b83` |
| book/chapters/ch13_preference_learning_alignment.tex | `b09ae8082db1fab8f67427cbfdc3296b993f5936677a47e67337f091fc1b5cd3` |
| book/chapters/ch14_reasoning_test_time_compute.tex | `a18569f7957a559c152a775fd2c016dcc2c666b75514b23d379a8e37ccb140ba` |
| book/chapters/ch15_multimodal_llms.tex | `b7acc91cbb23026b7ccce2755d444540c991f299ae0ded0a96271dc1304ef46e` |
| book/chapters/ch16_evaluation_safety_governance.tex | `a0c1492979d00b915e0cf55c2e3df58f280b4d5cccedfd283a211c45089b19c4` |
| book/chapters/ch17_research_frontiers_practice.tex | `34196be8bcb0f4d6146c21bb736e337eaa2384489936d125a7573905149ef2fa` |

Open P0/P1 blockers: 0

## Findings in the revision

| ID | Severity | Status | Scope | Finding | Disposition |
| --- | --- | --- | --- | --- | --- |
| DEC-01 | P1 | Closed | Chapter 3 | Full unmasked attention was described as invariant to permutations. | The text now derives equivariance and distinguishes the causal mask. |
| DEC-02 | P1 | Closed | Chapter 13 | An editing pass inverted the sign of the partition constant. | The optimum and selected solution now agree before and after taking a difference. |
| DEC-03 | P1 | Closed | Chapters 14 and 16 | Candidate coverage and selected-answer accuracy were conflated. | Both are defined independently with a finite-pool check. |
| DEC-04 | P2 | Closed | Navigation | A solution link fell on the next page after its exercise. | The complete exercise now stays together. All 68 solution and return destinations were checked. |

## Chapter Acceptance Matrix

Pass in the final column means the specific internal checks in this row found no remaining P0 or P1 defect. It does not certify every empirical statement or clear a public release.

| Chapter file | Chapter title | Topic | Computation or mechanism checked | Editorial comparison | Scope limit | Internal blocking status |
| --- | --- | --- | --- | --- | --- | --- |
| book/chapters/ch01_what_makes_language_models_large.tex | What Makes a Language Model Large | Likelihood and correctness | Recomputed the two-token perplexity and binary threshold example | Fixed weights in the four-arm manual comparison | The threshold example establishes no universal transition. | Pass |
| book/chapters/ch02_tokens_corpora_training_signals.tex | Tokens, Corpora, and Training Signals | Tokenization and sampling | Counted both BPE merges, mixture exposure and masked positions | Separated record sampling from token sampling | The worked corpus is hypothetical. | Pass |
| book/chapters/ch03_transformer_mechanics.tex | Transformer Mechanics | Causality | Checked permutation equivariance, a three-score softmax and a cached rectangular row | Compared the two Boolean mask meanings in PyTorch 2.12 | A mask defines visibility, not explanatory importance. | Pass |
| book/chapters/ch04_from_transformer_to_gpt.tex | From Transformer to GPT | Decoder training | Checked input and target offsets for the 17-token exercise | Normalized the temperature distribution over the full vocabulary | Greedy choice and a sample have different semantics. | Pass |
| book/chapters/ch05_llama_class_architectures.tex | LLaMA-Class Architectures | Shared KV heads | Recomputed head groups, the rotary offset and cache bytes | Used the same dimensions in the serving chapter | Cache capacity does not imply a matching speedup. | Pass |
| book/chapters/ch06_optimization_pretraining.tex | Optimization and Pretraining | Optimizer timing | Checked the warmup peak, schedule midpoint and optimizer step count | Distinguished processed positions from scored targets | The FLOP expression is a planning approximation. | Pass |
| book/chapters/ch07_distributed_training_systems.tex | Distributed Training Systems | Distributed updates | Recomputed ideal pipeline bubbles and uneven target weighting | Separated per-rank persistent memory from temporary gathers | An ideal schedule does not predict a particular cluster. | Pass |
| book/chapters/ch08_inference_serving.tex | Inference and Serving | Serving | Checked block occupancy, reservation arithmetic, percentiles and speculative correction | Used synthetic latencies with explicit denominators | No measured service benchmark is claimed. | Pass |
| book/chapters/ch09_supervised_instruction_tuning.tex | Supervised Instruction Tuning | Dialogue supervision | Recovered the three scored predictions and the loss denominator | Compared target masks with visibility and answer weighting | The prompt can influence gradients through later targets. | Pass |
| book/chapters/ch10_parameter_efficient_adaptation.tex | Parameter-Efficient Adaptation | Low-rank adaptation | Checked the rectangular parameter count and a first-step directional derivative | Recomputed the square rank table in both languages | Factor storage omits the frozen base and activations. | Pass |
| book/chapters/ch11_domain_language_adaptation.tex | Domain and Language Adaptation | Domain shift | Checked pooled versus per-string fertility and the cross-month counterexample | Paired the current passage with paraphrase and format interventions | Recovery under one intervention does not prove a unique cause. | Pass |
| book/chapters/ch12_retrieval_tools_agents.tex | Retrieval, Tools, and Agents | Retrieval and tools | Checked the sum-of-products versus product-of-sums example | Separated proposal, authorization and return in the mock runtime | The examples do not trigger live actions. | Pass |
| book/chapters/ch13_preference_learning_alignment.tex | Preference Learning and Alignment | Pairwise preference | Checked the positive partition constant, log odds and proxy reversal | Kept the old and reference policies distinct | Pairwise probability is not a generation frequency. | Pass |
| book/chapters/ch14_reasoning_test_time_compute.tex | Reasoning and Test-Time Compute | Inference budgets | Recomputed independent coverage, uniform selection and tied-group advantages | Separated training group size from the test-time selector | The single-question calculation assumes independent draws. | Pass |
| book/chapters/ch15_multimodal_llms.tex | Multimodal and Generative Foundation Models | Multimodal representations | Recomputed patch counts and reversed-frame control | Distinguished noise, corrupted inputs and velocity targets | Replay error and closed-loop outcomes are separate. | Pass |
| book/chapters/ch16_evaluation_safety_governance.tex | Evaluation, Safety, and Governance | Paired evaluation | Recomputed the disagreement standard error and the rare-event bound | Specified tie handling, denominator and independence assumptions | The event example is illustrative and gives no compliance decision. | Pass |
| book/chapters/ch17_research_frontiers_practice.tex | Research Frontiers and Practice Roadmap | Reproduction | Recomputed the two-by-two interaction and linked the closing cache exercise | Separated a unit test, a benchmark and a workload replay | A local check cannot verify deployment behavior. | Pass |

The internal register contains 17 passing chapter review rows, 17 chapter source fingerprints, 0 Open/Reopened P0/P1 blockers and 3 closed P0/P1 blockers.
