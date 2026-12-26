# Professor Review Register

2026-12-26

## Review Basis

This is the editor's technical re-evaluation of the revised manuscript, performed by Codex. It records the specific checks below and does not represent an independent professor's endorsement, a fresh GPT-5.5 review or a full human proofread. The previous register, including its older fingerprints, is retained in Git at `23b9dd8:notes/professor_review.md`. Independent editorial approval remains outstanding.

The primary text is `book/book.tex`. The Chinese readable edition in `book/book_zh.tex` contains additional practical material and is not a paragraph-for-paragraph translation. The tests include calculations on specified inputs, figure and table reading, source and citation checks, and bidirectional navigation between selected exercises and solutions. `make manuscript-audit` checks the recorded state. `make visual-audit` renders the pages. Neither substitutes for author approval.

### Cross-chapter revision and experimental checks

The editor compared the two editions with a model-assisted technical review. Suggestions were checked against the source, equations and worked examples. The review was advisory. It did not confer external approval. The companion program uses a hand-specified decoder and performs no training run on a public benchmark.

- Chapters 1–4 connect the manual to a single sequence and a shifted loss mask. The worked attention row gives 1 and 0.5 in the two heads. Restricted sampling gives 0.75 to 30, full-vocabulary sampling 0.25. Top-two filtering can select padding rather than the other number.
- Chapters 5–9 check the position-dependent transform in latent attention, six individual gradients, aggregation across replicas, cache invalidation and supervision of the last three targets. The program compares analytical gradients with finite differences. The serving exercise accounts separately for allocated blocks and occupied slots.
- Chapters 10–13 check the rank-one change to the output projection, weight reads, source-specific loss denominators, conflicting bulletins and suffix probabilities. The one-token preference margin is 0.2. The full response including the common suffix yields approximately 0.1803.
- Chapters 14–17 distinguish the two R1 training histories, specify population normalization, separate decision completion from the controller tick and test the response under all four cue combinations. The final plot comes from the reference calculation in `examples/manual.py`. Position sensitivity alone does not establish source attribution.
- All 126 combinations of token order, initial numeric weight and rotation angle in the browser exercise were compared with the Python calculation, including ties.

### Checks on the added illustrations

The December 26 pass paired the new diagrams and tables by label across the two editions. It checked the following reference calculations and interpretation boundaries in addition to the chapter matrix.

- Chapters 1–3. A two-step branch with probability 0.60 followed by 0.50 has mass 0.30. The example distinguishes it from the conditional probability. Recomputed document and byte denominators, tensor element counts, the online softmax rescaling, and the result 9/7 when masking comes too late.
- Chapters 4–6. Verified the shifted targets, temperature odds, gate signs, rotary periods, twelve expert assignments, 177,209,344 projection weights and a change in evaluation mixture that reverses the aggregate conclusion.
- Chapters 7–9. Checked the four-worker state totals, ring send volumes, three service schedules, per-request reservation floors, rounding error, truncation boundaries and the distinct 48/60 and 48/100 yields.
- Chapters 10–12. Recomputed a rank-one product, rank-eight factor sizes, domain-mixture crossing, retrieval coverage and the serial and parallel elapsed times. Checked the split between record lifetime, validity and authorization.
- Chapters 13–14. Checked clipping at both advantage signs, the probability slope at zero, order reversal counts, candidate selection, shared-prefix work and the example where greater coverage lowers selected accuracy.
- Chapter 15. Compared the DeepThinkVLA visibility diagram with the causal reasoning and parallel action stages. Checked the SimpleMemVLA video history and subtask interface, the reported 56.8 percentage-point gap, and the 90 ms and 210 ms scheduling examples. The timing examples and occluded-cube illustration are constructed. This check did not run robot experiments.
- Chapters 16–17. Recomputed the three tie conventions, calibration gaps, policy-row denominators, throughput interaction and the best discrete policy under the specified cost limit.

The final PDF check matched 68 exercise and solution destinations, including the extended cache question in Chapter 8 and the multimodal exercise in Chapter 15. In the atlas, all 18 contents entries, 151 plate bookmarks and 151 links back to the contents resolve to their intended pages.

## Current Chapter Source Fingerprints

The digests cover the current English chapter sources after stripping comments. Each record below corresponds to the technical review in the table that follows.

| Chapter file | Comment-stripped source SHA-256 |
| --- | --- |
| book/chapters/ch01_what_makes_language_models_large.tex | `2261902b2a4b0b614d76b1b56ab1e951a91c03a07bcb86c8fea24eb2c3f1abec` |
| book/chapters/ch02_tokens_corpora_training_signals.tex | `9f4cd79a42aee02f5ff9aee7258a5b2808082abdb14ee721e371aece8f888239` |
| book/chapters/ch03_transformer_mechanics.tex | `f410e86a32d74b84712df659057986a805d142772338de4f2ed04ea9e3781125` |
| book/chapters/ch04_from_transformer_to_gpt.tex | `721308341f67ef788ca4a72d668016c5e554be2702a7f2fa8a0112e43217a24e` |
| book/chapters/ch05_llama_class_architectures.tex | `bb09ac466c3603f28b45d11f6256493f6fea1684395ce968d42ad736bbf60706` |
| book/chapters/ch06_optimization_pretraining.tex | `fd19d45a00d1b5e9d5ab12b973c2fbccc5e133fbc64161d50b92ad4f64a7b0cd` |
| book/chapters/ch07_distributed_training_systems.tex | `bc0a2ec6ea94569293230cfc45b151243154e438a4d5ba221e071d1984f1fc4a` |
| book/chapters/ch08_inference_serving.tex | `c52175abe1e1532700d346dab3383c353f668c873feed1996239430fc2f8c0ba` |
| book/chapters/ch09_supervised_instruction_tuning.tex | `835edaaae81fc397e755e23b6e6f6cd1ce68daf28b0b78356a9a0aafde8fdb6a` |
| book/chapters/ch10_parameter_efficient_adaptation.tex | `7ade8649a13d5e93195a0ce4bbf8c6c798e2cc5036d5b746bf0240107fa4e7f9` |
| book/chapters/ch11_domain_language_adaptation.tex | `ee7b9c2479b241e177c041adc5bf581c8ea4f9892213917004691d1fd351e207` |
| book/chapters/ch12_retrieval_tools_agents.tex | `d2c326470a4c51b8f0c819f8da116ef33d6b42f05f17eee2429a5ade7fac28da` |
| book/chapters/ch13_preference_learning_alignment.tex | `95f8dd0dc5143cbd515f09a16ac2507870884cd13df164bd9e58a072b25d056e` |
| book/chapters/ch14_reasoning_test_time_compute.tex | `cd7b3ba274c7b47b4bf57832579f105c5964ea651defb81e6a62bbc15aadd51c` |
| book/chapters/ch15_multimodal_llms.tex | `b01a670e74ba03bd01010b56b83660c707fd4e85f709b5d5eff6c084b1afd3e8` |
| book/chapters/ch16_evaluation_safety_governance.tex | `ba5371c9663355e0085fa5b5ebfa2ba536f8f4cdc4088ecb67693437ae4b79c5` |
| book/chapters/ch17_research_frontiers_practice.tex | `f69e1151be86f3769c7f21a93877c36c019dfe734483eb38876067a5255934e4` |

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
