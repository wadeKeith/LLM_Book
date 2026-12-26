# Source Inventory

2026-12-25

The December text comparison examines the reference collection next to this checkout. The original course directory is now one subdirectory of `../LLM-learn/Reference`. Use `SOURCE_ROOT` for a different location of this same collection. This inventory measures files available to the comparison and makes no claim that all materials were consulted or that any of their contents can be redistributed.

Run `make source-inventory-check` to reproduce the counts. The totals exclude `LLM_Book`, hidden directories and Python cache directories.

- 66,493 regular source-root files.
- 289 MP4 files, 744 PDF files and 26 PPTX slide decks.
- 19,424 Python files, 470 notebooks by extension, 2,463 Markdown files and 1,025 text files.
- 23,815 provenance-readable text/code files. Seven files named as notebooks are saved HTML viewers. The scan includes their page text, without fetching a different underlying notebook.
- 10 readable files exceeded the 5,000,000 byte provenance-scan cap. They are listed below.

## Files outside the automated comparison

- `Frontier-AI-PhD-Curriculum/01_llm_core/stanford_cs336/cs336_assignment1_basics/tests/fixtures/tinystories_sample_5M.txt` (5,242,880 bytes)
- `Frontier-AI-PhD-Curriculum/09_3d_spatial_intelligence/repos/nerfstudio/docs/nerfology/model_components/visualize_cameras.ipynb` (7,576,126 bytes)
- `Frontier-AI-PhD-Curriculum/09_3d_spatial_intelligence/repos/nerfstudio/docs/nerfology/model_components/visualize_samples.ipynb` (7,161,821 bytes)
- `Frontier-AI-PhD-Curriculum/09_3d_spatial_intelligence/repos/nerfstudio/docs/nerfology/model_components/visualize_spatial_distortions.ipynb` (15,364,953 bytes)
- `Frontier-AI-PhD-Curriculum/10_robotics_simulators_datasets/repos/maniskill/examples/tutorials/1_quickstart.ipynb` (17,301,764 bytes)
- `Frontier-AI-PhD-Curriculum/12_alignment_interpretability_safety/repos/arena_3/chapter1_transformer_interp/exercises/monthly_algorithmic_problems/january24_caesar_cipher/training_model.ipynb` (5,736,444 bytes)
- `Frontier-AI-PhD-Curriculum/12_alignment_interpretability_safety/repos/transformer_lens/demos/Grokking_Demo.ipynb` (5,935,331 bytes)
- `Frontier-AI-PhD-Curriculum/13_audio_omnimodal_foundation_models/repos/internlm_xcomposer/InternLM-XComposer-2.5-OmniLive/online_demo/Backend/backend_ixc/third_party/melo/text/fr_phonemizer/example_ipa.txt` (11,784,078 bytes)
- `Frontier-AI-PhD-Curriculum/13_audio_omnimodal_foundation_models/repos/qwen3_omni/cookbooks/music_analysis.ipynb` (21,011,185 bytes)
- `Frontier-AI-PhD-Curriculum/13_audio_omnimodal_foundation_models/repos/slam_llm/examples/seld_spatialsoundqa/inference.ipynb` (7,491,764 bytes)
