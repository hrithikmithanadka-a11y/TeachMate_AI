import os
from document_module.pdf_processor import (
    extract_text_from_pdf
)

from document_module.content_cleaner import (
    prepare_content_for_ppt
)

from document_module.ppt_generator import (
    generate_ppt_from_text
)

from document_module.pdf_generator import (
    generate_worksheet_pdf
)


def test_complete_workflow(
    pdf_path,
    num_slides=5,
    difficulty="basic",
    output_format="both"
):

    try:

        print("\n================================")
        print("       TEACHMATE AI TEST")
        print("================================")

        # STEP 1: PDF EXTRACTION

        print("\n1. Extracting PDF content...")

        result = extract_text_from_pdf(pdf_path)

        print("PDF extraction successful!")

        print("Filename:", result["filename"])

        print("Pages:", result["page_count"])

        # OCR status

        if result.get("ocr_pages"):

            print(
                "OCR successfully processed pages:",
                result["ocr_pages"]
            )

        if result["needs_ocr"]:

            raise ValueError(
                "No readable text was extracted. "
                "Please check the PDF or OCR language."
            )

        # STEP 2: CONTENT CLEANING

        print("\n2. Cleaning extracted content...")

        cleaned = prepare_content_for_ppt(
            result["full_text"]
        )

        cleaned_text = cleaned["cleaned_text"]

        if not cleaned_text.strip():

            raise ValueError(
                "Content cleaning returned empty text."
            )

        print("Content cleaning successful!")

        print(
            "Total sections:",
            cleaned["total_sections"]
        )

        # STEP 3: DISPLAY SETTINGS

        print("\n3. Selected generation settings")

        print("Slides:", num_slides)

        print("Learning level:", difficulty)

        print("Output format:", output_format)

        # STEP 4: POWERPOINT GENERATION

        ppt_path = None

        if output_format in ["ppt", "both"]:

            print("\n4. Generating PowerPoint...")

            ppt_path = generate_ppt_from_text(

                text=cleaned_text,

                presentation_title=(
                    "TeachMate AI - "
                    + os.path.splitext(result["filename"])[0]
                ),

                num_slides=num_slides,

                difficulty=difficulty
            )

            print(
                "PowerPoint generated successfully:",
                ppt_path
            )

        # STEP 5: PDF GENERATION

        pdf_generated_path = None

        if output_format in ["pdf", "both"]:

            print("\n5. Generating study material PDF...")

            pdf_generated_path = generate_worksheet_pdf(

                title=(
                    "TeachMate AI - "
                    + os.path.splitext(result["filename"])[0]
                ),

                content=cleaned_text,

                difficulty=difficulty,

                source_reference=result["filename"]
            )

            print(
                "PDF generated successfully:",
                pdf_generated_path
            )

        # FINAL RESULT

        print("\n================================")

        print("ALL OPERATIONS COMPLETED!")

        print("================================")

        print("\nGenerated files:")

        if ppt_path:

            print("PPT:", ppt_path)

        if pdf_generated_path:

            print("PDF:", pdf_generated_path)

    except Exception as error:

        print("\nWORKFLOW ERROR:")

        print(str(error))


if __name__ == "__main__":

    import os

    pdf_path = input(
        "\nEnter your original PDF path: "
    ).strip().strip('"')

    num_slides = int(
        input("How many slides do you want? (1-30): ")
    )

    print("\nSelect learning level:")

    print("1. Basic")

    print("2. Intermediate")

    print("3. Advanced")

    level_choice = input(
        "Enter your choice (1/2/3): "
    ).strip()

    levels = {
        "1": "basic",
        "2": "intermediate",
        "3": "advanced"
    }

    difficulty = levels.get(level_choice)

    if not difficulty:

        print("Invalid learning level.")

        raise SystemExit

    print("\nSelect output format:")

    print("1. PPT")

    print("2. PDF")

    print("3. Both")

    format_choice = input(
        "Enter your choice (1/2/3): "
    ).strip()

    formats = {
        "1": "ppt",
        "2": "pdf",
        "3": "both"
    }

    output_format = formats.get(format_choice)

    if not output_format:

        print("Invalid output format.")

        raise SystemExit

    test_complete_workflow(
        pdf_path=pdf_path,
        num_slides=num_slides,
        difficulty=difficulty,
        output_format=output_format
    )