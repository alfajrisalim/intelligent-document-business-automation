from pathlib import Path

from pypdf import PdfReader


def extract_text_from_pdf(file_path: str) -> dict:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    reader = PdfReader(str(path))

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        extracted_pages.append({
            "page_number": page_number,
            "text": text.strip(),
        })

    full_text = "\n\n".join(
        page["text"] for page in extracted_pages
    )

    return {
        "total_pages": len(reader.pages),
        "total_characters": len(full_text),
        "full_text": full_text,
        "pages": extracted_pages,
    }
