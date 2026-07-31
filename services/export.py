"""DOCX rendering and best-effort PDF conversion utilities."""

import logging
import re
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

from docxtpl import DocxTemplate
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output"
TEMPLATE = ROOT / "templates" / "resume_template.docx"


def render_resume_docx(resume_json: dict) -> str:
    """Fill the DOCX template and return the generated filename."""
    OUTPUT.mkdir(exist_ok=True)
    doc = DocxTemplate(str(TEMPLATE))
    contact = resume_json.get("contact", {})
    skills = resume_json.get("skills", {})
    context = {**resume_json, "email": contact.get("email", ""), "phone": contact.get("phone", ""), "location": contact.get("location", ""), "linkedin": contact.get("linkedin", ""), "github": contact.get("github", ""), "portfolio": contact.get("portfolio", ""), "languages": ", ".join(skills.get("languages", [])), "tools": ", ".join(skills.get("tools", [])), "databases": ", ".join(skills.get("databases", []))}
    filename = f"resume_{datetime.now().strftime('%Y%m%d%H%M%S')}.docx"
    doc.render(context)
    doc.save(str(OUTPUT / filename))
    return filename


def render_cover_letter_docx(cover_letter: str) -> str:
    """Create a clean DOCX cover letter and return the generated filename."""
    OUTPUT.mkdir(exist_ok=True)
    document = Document()
    section = document.sections[0]
    section.top_margin = section.bottom_margin = Inches(0.5)
    section.left_margin = section.right_margin = Inches(0.7)
    style = document.styles["Normal"]
    style.font.name = "Aptos"
    style.font.size = Pt(10)
    for line in cover_letter.splitlines():
        clean_line = line.strip()
        paragraph = document.add_paragraph(clean_line)
        paragraph.paragraph_format.space_after = Pt(2 if clean_line else 0)
        paragraph.paragraph_format.line_spacing = 1.0
        if re.fullmatch(r"[A-Z][a-z]+ \d{1,2}, \d{4}", clean_line):
            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    filename = f"cover_letter_{datetime.now().strftime('%Y%m%d%H%M%S')}.docx"
    document.save(str(OUTPUT / filename))
    return filename


def convert_to_pdf(docx_path: str) -> str | None:
    """Convert a generated DOCX to PDF, returning None without crashing on failure."""
    source = Path(docx_path)
    if not source.is_absolute():
        source = OUTPUT / source
    try:
        soffice = shutil.which("soffice")
        if soffice:
            subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(OUTPUT), str(source)], check=True, capture_output=True, timeout=60)
            pdf = OUTPUT / f"{source.stem}.pdf"
            if pdf.exists():
                return pdf.name
        else:
            from docx2pdf import convert
            convert(str(source), str(OUTPUT))
            pdf = OUTPUT / f"{source.stem}.pdf"
            if pdf.exists():
                return pdf.name
    except Exception as error:
        logging.warning("PDF conversion failed: %s", error)
    logging.warning("No PDF was generated for %s", source.name)
    return None
