"""Build a Word file of vocabulary poems, with the English below each line.

Input: configs/vocab/poems/<language>/NN.txt
  Line 1:       # Title | English title
  Verse line:   text | English
  Empty line:   end of a stanza
Output: results/build_vocab_poems/<language>_poems.docx

Usage: python scripts/build_vocab_poems.py polish --lang-code pl-PL --intro "..."
"""

import argparse
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
FONT = "Georgia"
GREY = RGBColor(0x59, 0x59, 0x59)


def split_pair(line):
    """Return (text, English). Raise ValueError if the line has no single '|'."""
    text, english = line.split("|")
    return text.strip(), english.strip()


def parse_poem(source):
    """Return (title, English title, stanzas). A stanza is a list of pairs."""
    head, _, body = source.strip().partition("\n")
    stanzas = [
        [split_pair(line) for line in block.splitlines() if line.strip()]
        for block in body.strip().split("\n\n")
    ]
    return (*split_pair(head.lstrip("# ")), stanzas)


def set_language(run, code):
    """Set the proofing language, so that Word uses the correct dictionary."""
    lang = OxmlElement("w:lang")
    lang.set(qn("w:val"), code)
    run._r.get_or_add_rPr().append(lang)


def add_field(paragraph, instruction):
    """Add a Word field, for example a page number."""
    for kind, text in (("begin", None), (None, instruction), ("end", None)):
        run = paragraph.add_run()
        if kind:
            node = OxmlElement("w:fldChar")
            node.set(qn("w:fldCharType"), kind)
        else:
            node = OxmlElement("w:instrText")
            node.text = text
        run._r.append(node)


def set_up(document):
    """Set the page, the fonts, the heading style and the page number."""
    section = document.sections[0]
    section.page_width, section.page_height = Cm(21.59), Cm(27.94)
    section.left_margin = section.right_margin = Cm(2.54)
    section.top_margin = section.bottom_margin = Cm(2.2)
    for name, size in (("Normal", 11), ("Heading 1", 18), ("Title", 26)):
        style = document.styles[name]
        style.font.name, style.font.size = FONT, Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
        for theme in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            fonts.attrib.pop(qn(f"w:{theme}"), None)
        fonts.set(qn("w:hAnsi"), FONT)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(footer, "PAGE")


def add_verse(document, text, english, code, last):
    """Add one line and its English. Keep the two on the same page."""
    top = document.add_paragraph()
    top.paragraph_format.space_after = Pt(0)
    top.paragraph_format.keep_with_next = True
    set_language(top.add_run(text), code)
    below = document.add_paragraph()
    below.paragraph_format.left_indent = Cm(0.6)
    below.paragraph_format.space_after = Pt(16 if last else 5)
    run = below.add_run(english)
    run.italic, run.font.size, run.font.color.rgb = True, Pt(10), GREY
    set_language(run, "en-US")


def add_poem(document, number, poem, code):
    """Add one poem on a new page."""
    title, english, stanzas = poem
    heading = document.add_heading(level=1)
    heading.paragraph_format.page_break_before = True
    heading.paragraph_format.space_after = Pt(0)
    set_language(heading.add_run(f"{number}. {title}"), code)
    below = document.add_paragraph()
    below.paragraph_format.space_after = Pt(14)
    run = below.add_run(english)
    run.italic, run.font.color.rgb = True, GREY
    for stanza in stanzas:
        for index, (text, translation) in enumerate(stanza, 1):
            add_verse(document, text, translation, code, index == len(stanza))


def add_front(document, language, intro, poems, code):
    """Add the title, the introduction and the list of poems."""
    document.add_paragraph(f"{language.capitalize()} vocabulary poems", style="Title")
    for paragraph in filter(None, intro.split("\n")):
        document.add_paragraph(paragraph)
    for number, (title, english, _) in enumerate(poems, 1):
        line = document.add_paragraph()
        line.paragraph_format.space_after = Pt(1)
        set_language(line.add_run(f"{number}. {title}"), code)
        run = line.add_run(f"  {english}")
        run.italic, run.font.color.rgb = True, GREY


def build(language, code, intro):
    """Write the Word file and return its path."""
    folder = ROOT / "configs/vocab/poems" / language
    poems = [parse_poem(p.read_text()) for p in sorted(folder.glob("[0-9]*.txt"))]
    document = Document()
    set_up(document)
    add_front(document, language, intro, poems, code)
    for number, poem in enumerate(poems, 1):
        add_poem(document, number, poem, code)
    out = ROOT / "results/build_vocab_poems" / f"{language}_poems.docx"
    out.parent.mkdir(parents=True, exist_ok=True)
    document.core_properties.title = f"{language.capitalize()} vocabulary poems"
    document.save(out)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("language")
    parser.add_argument("--lang-code", required=True)
    parser.add_argument("--intro", default="")
    options = parser.parse_args()
    print(build(options.language, options.lang_code, options.intro))
