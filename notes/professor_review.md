# Professor Review Register

2026-12-25

## Review Basis

This is the editor's technical re-evaluation of the revised manuscript, performed by Codex. It records the specific checks below and does not represent an independent professor's endorsement, a fresh GPT-5.5 review or a full human proofread. The previous register, including its older fingerprints, is retained in Git at `23b9dd8:notes/professor_review.md`. Independent editorial approval remains outstanding.

The primary text is `book/book.tex`. The Chinese readable edition in `book/book_zh.tex` contains additional practical material and is not a paragraph-for-paragraph translation. The tests include calculations on specified inputs, figure and table reading, source and citation checks, and bidirectional navigation between selected exercises and solutions. `make manuscript-audit` checks the recorded state. `make visual-audit` renders the pages. Neither substitutes for author approval.

## Current Chapter Source Fingerprints

The digests cover the current English chapter sources after stripping comments. Each record below corresponds to the technical review in the table that follows.

| Chapter file | Comment-stripped source SHA-256 |
| --- | --- |
| book/chapters/ch01_what_makes_language_models_large.tex | `34d18059c86807af4dae981854e8b1189a39b9f732a81813cc23a48049ae8698` |
| book/chapters/ch02_tokens_corpora_training_signals.tex | `a8e46786638688385839c2d343a3af65c1893867a6b26fbebdde206cd3015548` |
| book/chapters/ch03_transformer_mechanics.tex | `65821b46d2c21665dd65529a3ca16bd5b7734c1f9bf59f08b02ca8ef65a73405` |
| book/chapters/ch04_from_transformer_to_gpt.tex | `a4c9a138d29f72ce9368b2d74344e6bc65caedbfdb605b4b5642f42ab4e9371f` |
| book/chapters/ch05_llama_class_architectures.tex | `cfb3e3bc55c6aa6ea591ec4232932072fc11f8006f61c308363241f19e3b15f0` |
| book/chapters/ch06_optimization_pretraining.tex | `ffda79933e9602380fa4e2b0ce4b171b729a4d149af197239d7a852894c743fb` |
| book/chapters/ch07_distributed_training_systems.tex | `743c6dbec32cc0c9d87f9b827eb67cf462dd8957b5d22cab058bf149f5564dc4` |
| book/chapters/ch08_inference_serving.tex | `321e195ebe595a59c74191d9015e06b9c59ac95119ba1034b55f0f9c75840501` |
| book/chapters/ch09_supervised_instruction_tuning.tex | `9ffdbd1f3459c7b549486e9d9f19984a8533aaac8669429eeecda0eec00c3157` |
| book/chapters/ch10_parameter_efficient_adaptation.tex | `d8f1ca884bb4e2c665a23aba779fee70c11349d1a1131f49d019e42bfa885e20` |
| book/chapters/ch11_domain_language_adaptation.tex | `3a2542b08a9fb5457de5152e89e7d3e45c6721b117d046ab65358707fe4ed7f6` |
| book/chapters/ch12_retrieval_tools_agents.tex | `777187b8717c03c79f7b44ad41a89a9c26feba73ca0928e76e2c66e39ddd52e3` |
| book/chapters/ch13_preference_learning_alignment.tex | `53763dc72741446f78575fa683aa0b4629192a96c79237581f57338f56620d74` |
| book/chapters/ch14_reasoning_test_time_compute.tex | `c9501fab447c9457cfbbb8bf7202ed71f3dbcae1594a9c47133f23484ae30c34` |
| book/chapters/ch15_multimodal_llms.tex | `cb3583f274eef541481c110108eb6ae9b31c2e6190e9f2c4b50a3e095a063f77` |
| book/chapters/ch16_evaluation_safety_governance.tex | `1733cb9fe22995ebfa771f983d3b43ed31c8cdeeee494fb9adff0104cf2cfcf0` |
| book/chapters/ch17_research_frontiers_practice.tex | `132d156406143d22d050ae9b9b919e6407967a235286849d9a44875f9fbeee62` |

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
