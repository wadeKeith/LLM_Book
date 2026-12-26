# Publication handoff

Version: 2026.12.26
Date: 2026-12-26

## Publication record

- [GitHub Release](https://github.com/wadeKeith/LLM_Book/releases/tag/v2026.12.26)
- [Book website](https://yincheng429.cn/LLM_Book/)
- [DOI 10.5281/zenodo.25653387](https://doi.org/10.5281/zenodo.25653387) · [Zenodo · All versions](https://doi.org/10.5281/zenodo.20691215)
- [OSF project](https://osf.io/m85qj/)
- [Citation metadata](../CITATION.cff)
- [Archive metadata](../.zenodo.json)
- [Release contents and checksums](release_notes.md)

## Provenance

The GitHub Release contains `book.pdf`, `book_zh.pdf`, `atlas.pdf`, `LLM_Book-sources-v2026.12.26.zip` and `SHA256SUMS.txt`. GitHub generates its own source archives from the tag. Zenodo archived the tagged repository as a book using the release integration. The archived PDF files match the GitHub attachments byte for byte. The new version DOI was issued after GitHub created the tag and is recorded in the default branch and Release citation. The Zenodo series DOI links all editions. A version DOI belongs to a specific archive.

The OSF mirror uses the existing project. Uploading the English and Chinese PDFs under their original filenames preserves file history. The atlas is the third publication file.

## Checks

Verify the tag, latest-release status and SHA-256 digests of every release asset. Compare the three PDFs inside the Zenodo archive and in OSF Storage with the released files. Check the citation and download URLs on the live website and README. The author-maintained reuse terms are recorded in `RIGHTS.md`.

```sh
make publication-readiness
```
