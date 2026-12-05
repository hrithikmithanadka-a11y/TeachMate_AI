import os
import re

from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)

from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)

from xml.sax.saxutils import escape


# ==========================================
# PROJECT PATH
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

GENERATED_FOLDER = os.path.join(
    BASE_DIR,
    "generated"
)


# ==========================================
# CREATE GENERATED FOLDER
# ==========================================

def create_generated_folder():

    os.makedirs(
        GENERATED_FOLDER,
        exist_ok=True
    )


# ==========================================
# PAGE NUMBER AND FOOTER
# ==========================================

def add_page_number(canvas, document):

    canvas.saveState()

    page_width, _ = A4

    canvas.setFont(
        "Helvetica",
        9
    )

    canvas.setFillColor(
        colors.HexColor("#777777")
    )

    canvas.drawString(
        0.7 * inch,
        0.4 * inch,
        "TeachMate AI"
    )

    canvas.drawRightString(
        page_width - 0.7 * inch,
        0.4 * inch,
        f"Page {document.page}"
    )

    canvas.restoreState()


# ==========================================
# GENERATE EDUCATIONAL PDF
# ==========================================

def generate_worksheet_pdf(
    title,
    content,
    filename=None,
    difficulty="basic",
    source_reference=None
):

    # Validate content

    if not title or not str(title).strip():

        raise ValueError(
            "Title cannot be empty."
        )

    if not content or not str(content).strip():

        raise ValueError(
            "Content cannot be empty."
        )

    # Validate learning level

    difficulty = str(difficulty).lower().strip()

    allowed_levels = [
        "basic",
        "intermediate",
        "advanced"
    ]

    if difficulty not in allowed_levels:

        raise ValueError(
            "Invalid learning level."
        )

    create_generated_folder()

    # ======================================
    # FILE NAME
    # ======================================

    if not filename:

        filename = (
            "TeachMate_Worksheet_"
            + datetime.now().strftime(
                "%Y%m%d_%H%M%S_%f"
            )
            + ".pdf"
        )

    if not filename.lower().endswith(".pdf"):

        filename += ".pdf"

    filename = os.path.basename(filename)

    file_path = os.path.join(
        GENERATED_FOLDER,
        filename
    )

    # ======================================
    # DOCUMENT SETTINGS
    # ======================================

    document = SimpleDocTemplate(

        file_path,

        pagesize=A4,

        rightMargin=0.7 * inch,

        leftMargin=0.7 * inch,

        topMargin=0.8 * inch,

        bottomMargin=0.8 * inch
    )

    # ======================================
    # STYLES
    # ======================================

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(

        "CustomTitle",

        parent=styles["Title"],

        fontName="Helvetica-Bold",

        fontSize=23,

        leading=30,

        textColor=colors.HexColor("#173B63"),

        alignment=TA_CENTER,

        spaceAfter=15
    )

    subtitle_style = ParagraphStyle(

        "Subtitle",

        parent=styles["Normal"],

        alignment=TA_CENTER,

        fontSize=10,

        leading=15,

        textColor=colors.grey,

        spaceAfter=15
    )

    heading_style = ParagraphStyle(

        "CustomHeading",

        parent=styles["Heading2"],

        fontName="Helvetica-Bold",

        fontSize=15,

        leading=20,

        textColor=colors.HexColor("#245B8F"),

        spaceBefore=15,

        spaceAfter=10
    )

    body_style = ParagraphStyle(

        "CustomBody",

        parent=styles["BodyText"],

        fontName="Helvetica",

        fontSize=11,

        leading=17,

        textColor=colors.HexColor("#333333"),

        spaceAfter=10,

        alignment=0
    )

    bullet_style = ParagraphStyle(

        "BulletStyle",

        parent=body_style,

        leftIndent=18,

        firstLineIndent=-10,

        spaceAfter=8
    )

    # ======================================
    # BUILD PDF CONTENT
    # ======================================

    story = []

    # Title

    story.append(
        Paragraph(
            escape(str(title)),
            title_style
        )
    )

    # Subtitle

    story.append(
        Paragraph(
            "Educational Study Material | TeachMate AI",
            subtitle_style
        )
    )

    # Learning level

    story.append(
        Paragraph(
            f"<b>Learning Level:</b> "
            f"{escape(difficulty.title())}",
            subtitle_style
        )
    )

    # Source reference

    if source_reference:

        story.append(
            Paragraph(
                f"<b>Source:</b> "
                f"{escape(str(source_reference))}",
                subtitle_style
            )
        )

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#245B8F")
        )
    )

    story.append(
        Spacer(1, 20)
    )

    # ======================================
    # PROCESS CONTENT
    # ======================================

    lines = str(content).splitlines()

    for line in lines:

        line = line.strip()

        if not line:

            story.append(
                Spacer(1, 5)
            )

            continue

        # Main heading

        if line.startswith("# "):

            heading = line[2:].strip()

            story.append(
                Paragraph(
                    escape(heading),
                    heading_style
                )
            )

        # Subheading

        elif line.startswith("## "):

            heading = line[3:].strip()

            story.append(
                Paragraph(
                    escape(heading),
                    heading_style
                )
            )

        # Bullet points

        elif re.match(r"^[-*]\s+", line):

            bullet_text = re.sub(
                r"^[-*]\s+",
                "",
                line
            )

            story.append(
                Paragraph(
                    "&#8226; " + escape(bullet_text),
                    bullet_style
                )
            )

        # Numbered lists

        elif re.match(r"^\d+[\.)]\s+", line):

            story.append(
                Paragraph(
                    escape(line),
                    body_style
                )
            )

        # Normal paragraphs

        else:

            story.append(
                Paragraph(
                    escape(line),
                    body_style
                )
            )

    # ======================================
    # GENERATE PDF
    # ======================================

    document.build(

        story,

        onFirstPage=add_page_number,

        onLaterPages=add_page_number
    )

    return file_path