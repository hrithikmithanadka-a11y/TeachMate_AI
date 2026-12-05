import fitz

def extract_pdf_text(filepath):

    document = fitz.open(filepath)

    extracted_text = ""

    for page_number, page in enumerate(document):
        text = page.get_text()

        extracted_text += (
            f"\nPage {page_number + 1}:\n{text}\n"
        )

    document.close()

    return extracted_text