import fitz
import os
import io
import pytesseract

from PIL import Image

from document_module.content_cleaner import clean_text


# ==========================================
# TESSERACT OCR CONFIGURATION
# ==========================================

pytesseract.pytesseract.tesseract_cmd = (
    r"D:\Program Files\Tesseract-OCR\tesseract.exe"
)


# ==========================================
# CUSTOM ERROR
# ==========================================

class PDFProcessingError(Exception):
    """Custom error for PDF processing."""
    pass


# ==========================================
# EXTRACT TEXT FROM ONE PDF PAGE
# ==========================================

def extract_page_text(page, language="eng"):

    # First attempt normal PDF text extraction

    text = page.get_text("text").strip()

    # If sufficient text exists, use it directly

    if len(text) >= 20:

        return clean_text(text), False

    # Otherwise, perform OCR on the page

    try:

        pix = page.get_pixmap(
            matrix=fitz.Matrix(3, 3),
            alpha=False
        )

        image_bytes = pix.tobytes("png")

        image = Image.open(
            io.BytesIO(image_bytes)
        )

        ocr_text = pytesseract.image_to_string(
            image,
            lang=language,
            config="--psm 6"
        )

        cleaned_ocr_text = clean_text(
            ocr_text
        )

        # Use OCR text if successfully extracted

        if cleaned_ocr_text:

            return cleaned_ocr_text, True

        # Preserve any original text if OCR finds nothing

        return clean_text(text), False

    except Exception as error:

        raise PDFProcessingError(
            f"OCR processing failed: {str(error)}"
        )


# ==========================================
# PROCESS COMPLETE PDF DOCUMENT
# ==========================================

def process_pdf_document(
    document,
    filename,
    language="eng"
):

    if document.is_encrypted:

        raise PDFProcessingError(
            "Password-protected PDFs are not supported."
        )

    if len(document) == 0:

        raise PDFProcessingError(
            "The PDF document is empty."
        )

    pages = []
    full_text = []
    ocr_pages = []

    for page_index, page in enumerate(document):

        page_number = page_index + 1

        # Extract text and perform OCR if necessary

        extracted_text, used_ocr = extract_page_text(
            page,
            language
        )

        pages.append({

            "page_number": page_number,

            "text": extracted_text,

            "used_ocr": used_ocr

        })

        if used_ocr:

            ocr_pages.append(page_number)

        if extracted_text:

            full_text.append(
                f"[Page {page_number}]\n{extracted_text}"
            )

    combined_text = "\n\n".join(full_text)

    return {

        "filename": filename,

        "page_count": len(pages),

        "pages": pages,

        "full_text": combined_text,

        "ocr_pages": ocr_pages,

        "needs_ocr": not bool(combined_text.strip())

    }


# ==========================================
# EXTRACT TEXT FROM PDF FILE PATH
# ==========================================

def extract_text_from_pdf(
    pdf_path,
    language="eng"
):

    if not os.path.exists(pdf_path):

        raise PDFProcessingError(
            f"PDF file not found: {pdf_path}"
        )

    if not pdf_path.lower().endswith(".pdf"):

        raise PDFProcessingError(
            "Only PDF files are supported."
        )

    try:

        with fitz.open(pdf_path) as document:

            return process_pdf_document(
                document,
                os.path.basename(pdf_path),
                language
            )

    except PDFProcessingError:

        raise

    except Exception as error:

        raise PDFProcessingError(
            f"Unable to process PDF: {str(error)}"
        )


# ==========================================
# EXTRACT TEXT FROM UPLOADED PDF BYTES
# ==========================================

def extract_text_from_bytes(
    pdf_bytes,
    language="eng"
):

    try:

        with fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        ) as document:

            return process_pdf_document(
                document,
                "uploaded_document.pdf",
                language
            )

    except PDFProcessingError:

        raise

    except Exception as error:

        raise PDFProcessingError(
            f"Unable to read uploaded PDF: {str(error)}"
        )