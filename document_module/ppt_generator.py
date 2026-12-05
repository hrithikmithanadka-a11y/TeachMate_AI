import os
import re
from datetime import datetime

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import (
    PP_ALIGN,
    MSO_ANCHOR,
    MSO_AUTO_SIZE
)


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
# THEME COLOURS
# ==========================================

NAVY = RGBColor(24, 43, 73)
BLUE = RGBColor(39, 91, 145)
WHITE = RGBColor(255, 255, 255)
DARK = RGBColor(45, 52, 64)
GREY = RGBColor(110, 120, 130)


# ==========================================
# CREATE OUTPUT FOLDER
# ==========================================

def create_generated_folder():

    os.makedirs(
        GENERATED_FOLDER,
        exist_ok=True
    )


# ==========================================
# CLEAN TEXT
# ==========================================

def prepare_text(text):

    text = re.sub(
        r'\s+',
        ' ',
        text
    )

    return text.strip()


# ==========================================
# SPLIT TEXT INTO SENTENCES
# ==========================================

def split_into_bullets(text):

    sentences = re.split(
        r'(?<=[.!?])\s+',
        prepare_text(text)
    )

    return [
        sentence.strip()
        for sentence in sentences
        if len(sentence.strip()) > 5
    ]


# ==========================================
# DISTRIBUTE CONTENT INTO SLIDES
# ==========================================

def distribute_content(text, number_of_slides):

    sentences = split_into_bullets(text)

    if not sentences:
        return []

    number_of_slides = min(
        number_of_slides,
        len(sentences)
    )

    chunks = []

    total = len(sentences)

    for index in range(number_of_slides):

        start = index * total // number_of_slides

        end = (index + 1) * total // number_of_slides

        chunks.append(
            sentences[start:end]
        )

    return chunks


# ==========================================
# EXTRACT HEADING
# ==========================================

def extract_heading(text, index):

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if not lines:

        return f"Key Concepts {index}"

    heading = lines[0]

    heading = re.sub(
        r"^[\d.\-\s]+",
        "",
        heading
    )

    if 3 <= len(heading) <= 75:

        return heading

    return f"Important Concepts {index}"


# ==========================================
# ADD FOOTER
# ==========================================

def add_footer(slide, slide_number):

    box = slide.shapes.add_textbox(
        Inches(11.7),
        Inches(7.05),
        Inches(1),
        Inches(0.25)
    )

    paragraph = box.text_frame.paragraphs[0]

    paragraph.text = str(slide_number)

    paragraph.font.size = Pt(10)

    paragraph.font.color.rgb = GREY

    paragraph.alignment = PP_ALIGN.RIGHT


# ==========================================
# CREATE TITLE SLIDE
# ==========================================

def create_title_slide(
    prs,
    title,
    difficulty
):

    slide = prs.slides.add_slide(
        prs.slide_layouts[6]
    )

    slide.background.fill.solid()

    slide.background.fill.fore_color.rgb = NAVY

    title_box = slide.shapes.add_textbox(
        Inches(1),
        Inches(2.3),
        Inches(11.3),
        Inches(1.5)
    )

    title_frame = title_box.text_frame

    title_frame.word_wrap = True

    paragraph = title_frame.paragraphs[0]

    paragraph.text = title

    paragraph.font.size = Pt(34)

    paragraph.font.bold = True

    paragraph.font.color.rgb = WHITE

    paragraph.alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(
        Inches(2),
        Inches(4),
        Inches(9.3),
        Inches(0.8)
    )

    subtitle = subtitle_box.text_frame.paragraphs[0]

    subtitle.text = (
        f"Prepared using TeachMate AI | "
        f"{difficulty.title()} Level"
    )

    subtitle.font.size = Pt(18)

    subtitle.font.color.rgb = WHITE

    subtitle.alignment = PP_ALIGN.CENTER

    return slide


# ==========================================
# CREATE CONTENT SLIDE
# ==========================================

def create_content_slide(
    prs,
    heading,
    bullet_points,
    slide_number
):

    slide = prs.slides.add_slide(
        prs.slide_layouts[6]
    )

    slide.background.fill.solid()

    slide.background.fill.fore_color.rgb = WHITE

    # Heading

    heading_box = slide.shapes.add_textbox(
        Inches(0.65),
        Inches(0.4),
        Inches(12),
        Inches(0.8)
    )

    heading_frame = heading_box.text_frame

    heading_frame.word_wrap = True

    heading_paragraph = heading_frame.paragraphs[0]

    heading_paragraph.text = heading

    heading_paragraph.font.size = Pt(28)

    heading_paragraph.font.bold = True

    heading_paragraph.font.color.rgb = BLUE

    # Underline

    line = slide.shapes.add_shape(
        1,
        Inches(0.65),
        Inches(1.35),
        Inches(12),
        Inches(0.035)
    )

    line.fill.solid()

    line.fill.fore_color.rgb = BLUE

    line.line.fill.background()

    # Content

    content_box = slide.shapes.add_textbox(
        Inches(0.85),
        Inches(1.7),
        Inches(11.6),
        Inches(4.9)
    )

    frame = content_box.text_frame

    frame.clear()

    frame.word_wrap = True

    frame.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE

    frame.vertical_anchor = MSO_ANCHOR.TOP

    for index, point in enumerate(bullet_points):

        paragraph = (
            frame.paragraphs[0]
            if index == 0
            else frame.add_paragraph()
        )

        paragraph.text = point

        paragraph.level = 0

        paragraph.font.size = Pt(19)

        paragraph.font.color.rgb = DARK

        paragraph.space_after = Pt(15)

    add_footer(
        slide,
        slide_number
    )

    return slide


# ==========================================
# CREATE FINAL SLIDE
# ==========================================

def create_final_slide(prs):

    slide = prs.slides.add_slide(
        prs.slide_layouts[6]
    )

    slide.background.fill.solid()

    slide.background.fill.fore_color.rgb = NAVY

    box = slide.shapes.add_textbox(
        Inches(2),
        Inches(3),
        Inches(9),
        Inches(1)
    )

    paragraph = box.text_frame.paragraphs[0]

    paragraph.text = "Thank You!"

    paragraph.font.size = Pt(36)

    paragraph.font.bold = True

    paragraph.font.color.rgb = WHITE

    paragraph.alignment = PP_ALIGN.CENTER

    return slide


# ==========================================
# MAIN PPT GENERATOR
# ==========================================

def generate_ppt_from_text(
    text,
    filename=None,
    presentation_title="TeachMate AI Learning Presentation",
    num_slides=6,
    difficulty="basic"
):

    if not text or not text.strip():

        raise ValueError(
            "No text available to create PowerPoint."
        )

    # Validate slide count

    try:

        num_slides = int(num_slides)

    except (TypeError, ValueError):

        raise ValueError(
            "Slide count must be a valid integer."
        )

    if num_slides < 1 or num_slides > 30:

        raise ValueError(
            "Slide count must be between 1 and 30."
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
            "Difficulty must be basic, intermediate or advanced."
        )

    create_generated_folder()

    # Generate filename

    if not filename:

        filename = (
            "TeachMate_Presentation_"
            + datetime.now().strftime("%Y%m%d_%H%M%S")
            + ".pptx"
        )

    if not filename.lower().endswith(".pptx"):

        filename += ".pptx"

    filename = os.path.basename(filename)

    file_path = os.path.join(
        GENERATED_FOLDER,
        filename
    )

    # Create presentation

    prs = Presentation()

    prs.slide_width = Inches(13.333)

    prs.slide_height = Inches(7.5)

    # One-slide presentation

    if num_slides == 1:

        slide = create_title_slide(
            prs,
            presentation_title,
            difficulty
        )

        # Add a short content preview to the title slide

        box = slide.shapes.add_textbox(
            Inches(1.5),
            Inches(5.1),
            Inches(10.3),
            Inches(1)
        )

        paragraph = box.text_frame.paragraphs[0]

        paragraph.text = prepare_text(text)[:250]

        paragraph.font.size = Pt(15)

        paragraph.font.color.rgb = WHITE

        paragraph.alignment = PP_ALIGN.CENTER

        prs.save(file_path)

        return file_path

    # Title slide

    create_title_slide(
        prs,
        presentation_title,
        difficulty
    )

    # Available content slides

    requested_content_slides = num_slides - 2

    slide_contents = distribute_content(
        text,
        requested_content_slides
    )

    # Content slides

    for index, bullet_points in enumerate(
        slide_contents,
        start=1
    ):

        heading = f"Key Concepts {index}"

        if bullet_points:

            heading = extract_heading(
                bullet_points[0],
                index
            )

        create_content_slide(
            prs,
            heading,
            bullet_points,
            index + 1
        )

    # Final slide

    create_final_slide(prs)

    # Save presentation

    prs.save(file_path)

    return file_path