import re


def clean_text(text):
    """Clean extracted PDF text."""

    if not text:
        return ""

    text = text.replace("\x00", "")
    text = re.sub(r"-\s*\n\s*", "", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def split_into_paragraphs(text):
    """Divide text into readable paragraphs."""

    text = clean_text(text)

    paragraphs = re.split(r"\n\s*\n", text)

    return [
        paragraph.strip()
        for paragraph in paragraphs
        if paragraph.strip()
    ]


def split_into_sections(text, max_length=500):
    """Divide content into manageable sections."""

    paragraphs = split_into_paragraphs(text)

    sections = []
    current_section = ""

    for paragraph in paragraphs:

        if len(current_section) + len(paragraph) > max_length:

            if current_section:
                sections.append(current_section.strip())

            current_section = paragraph

        else:

            current_section += "\n" + paragraph

    if current_section:
        sections.append(current_section.strip())

    return sections


def prepare_content_for_ppt(text):
    """Prepare extracted content for PowerPoint generation."""

    cleaned_text = clean_text(text)

    sections = split_into_sections(cleaned_text)

    return {
        "cleaned_text": cleaned_text,
        "sections": sections,
        "total_sections": len(sections)
    }