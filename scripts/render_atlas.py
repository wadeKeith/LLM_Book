#!/usr/bin/env python3
"""Pair the two books' floats and printed page references for the visual atlas."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1] / "book"
FLOAT = re.compile(r"\\begin\{(figure|table)\}(.*?)\\end\{\1\}", re.S)
LABEL = re.compile(r"\\caption\{(.*?)\}\\label\{(fig|tab):(?:zh-)?([^}]+)\}", re.S)
PAGE = re.compile(r"\\newlabel\{(?:fig|tab):(?:zh-)?([^}]+)\}\{\{([^}]+)\}\{(\d+)\}")


@dataclass(frozen=True)
class Panel:
    number: str
    page: str
    kind: str
    content: str
    caption: str

    def render(self, chinese: bool) -> str:
        if chinese:
            lang, label, ref, size = "Chinese", ("图", "表"), f"中文稿第 {self.page} 页", r"\small"
        else:
            lang, label, ref, size = "English", ("Figure", "Table"), f"English edition, p. {self.page}", r"\fontsize{11.2}{13.7}\selectfont"
        name = label[self.kind == "table"]
        return (
            rf"\begin{{PlatePanel}}{{\Select{lang}}}{{{name} {self.number}}}{{{ref}}}" + "\n"
            + self.content + "\n"
            + rf"\PlateCaption{{{size}}}{{{self.caption}}}" + "\n"
            + r"\end{PlatePanel}"
        )


def resolve_citations(text: str, aux: str) -> str:
    numbers = dict(re.findall(r"\\bibcite\{([^}]+)\}\{(\d+)\}", aux))
    return re.sub(r"\\cite\{([^}]+)\}", lambda m: "[" + ", ".join(
        numbers[key.strip()] for key in m[1].split(",")
    ) + "]", text)


def read_panels(files: list[Path], aux: str) -> dict[str, Panel]:
    panels = {}
    for file in files:
        pages = {key: (number, page) for key, number, page in PAGE.findall(file.with_suffix(".aux").read_text())}
        for kind, block in FLOAT.findall(file.read_text()):
            (caption, prefix, key), = LABEL.findall(block)
            if key in panels or not kind.startswith(prefix):
                raise ValueError(f"Unexpected label in {file.name}: {key}")
            if kind == "figure":
                macro, = re.findall(r"\\Fig[A-Za-z]+", block)
                content = r"\PlateFigure{" + macro + "}"
            else:
                content, = re.findall(r"\\TableSetup.*?\\end\{tabular\}", block, re.S)
                if key == "run-card-template":
                    content = content.replace(r"\begin{tabular}", r"\CompactRows\begin{tabular}")
            panels[key] = Panel(*pages[key], kind, content, resolve_citations(caption, aux))
    return panels


def main() -> None:
    # The Chinese edition adds one investigation with four review questions per chapter.
    zh = BOOK / "book_zh.tex"
    zh_aux = zh.with_suffix(".aux").read_text()
    en_files = sorted((BOOK / "chapters").glob("ch*.tex")) + [BOOK / "appendix.tex"]
    chinese = read_panels([zh], zh_aux)
    english = read_panels(en_files, (BOOK / "book.aux").read_text())
    topics = re.findall(r"\\AtlasTitle\{([^}]+)\}", (BOOK / "atlas.tex").read_text())
    if list(chinese) != topics or set(english) - set(chinese):
        raise ValueError("Align the atlas titles and both books' figure and table labels.")
    contents, pages = [], []
    chapters = zh.read_text().split(r"\chapter{")[1:]
    for n, chapter in enumerate(chapters, 1):
        title = chapter.split("}")[0].replace(r"\Transformer", "Transformer")
        code, name = (f"{n:02d}", f"第 {n} 章") if n <= 17 else ("A", "附录")
        keys = [key for _, _, key in LABEL.findall(chapter)]
        cases = [key for key in keys if key not in english]
        if len(cases) != int(n <= 17):
            raise ValueError(f"Unexpected unpaired panel in {title}: {cases}")
        start, end = len(pages) + 3, len(pages) + 2 + len(keys)
        span = f"{start}--{end}" if end > start else str(start)
        contents.append(rf"\ContentsRow{{{n}}}{{{code}}}{{{title}}}{{{span}}}")
        for pos, key in enumerate(keys, 1):
            panel = chinese[key]
            lines = []
            if pos == 1:
                lines.append(rf"\hypertarget{{ch{n}}}{{}}\pdfbookmark[0]{{{name} {title}}}{{group{n}}}")
            lines.append(rf"\PlateHeader{{{key}}}{{{name}\quad {title}}}{{{pos:02d}\quad / \quad {len(keys):02d}}}")
            if key in english:
                other = english[key]
                if panel.kind != other.kind or (panel.kind == "figure" and panel.content != other.content):
                    raise ValueError(f"Different figures or panel types for {key}")
                lines.extend([panel.render(True), r"\vfill\Hairline\vfill", other.render(False), r"\PlateFooter{中英对照}"])
            else:
                case = chapter.split(r"\section{")[-2]
                intro = next(s for s in case.splitlines()[1:] if s and not s.startswith("\\"))
                intro = intro.replace(r"\ref{tab:zh-" + key + "}", panel.number)
                questions = re.findall(r"(?m)^\\item .+$", chapter.split(r"\noindent\textbf{练习。}")[-1])[-4:]
                if len(questions) != 4:
                    raise ValueError(f"Expected four practice questions in {title}")
                lines.extend([r"\StepTitle{情境}", resolve_citations(intro, zh_aux) + r"\par\vfill",
                              panel.render(True), r"\vfill\StepTitle{复核练习}\begin{enumerate}\small",
                              *questions, r"\end{enumerate}", r"\PlateFooter{实践案例}"])
            pages.append("\n".join(lines))
    result = "\n".join([*contents, r"\vfill\Hairline\clearpage", *pages, ""])
    output = BOOK / "atlas-pages.tex"
    if not output.exists() or output.read_text() != result:
        output.write_text(result)
    print(f"Atlas: {len(english)} paired plates, {len(pages) - len(english)} cases, {len(pages) + 2} pages")


if __name__ == "__main__":
    main()
