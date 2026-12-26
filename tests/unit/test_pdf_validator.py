
import pytest
from io import BytesIO

from fastapi import HTTPException, UploadFile

from app.utils.file_validator import validate_pdf_file


@pytest.mark.asyncio
async def test_valid_pdf():
    content = b"%PDF-1.4\nTest PDF content"

    file = UploadFile(
        filename="invoice.pdf",
        file=BytesIO(content),
        headers={"content-type": "application/pdf"},
    )

    await validate_pdf_file(file)

    assert await file.read() == content


@pytest.mark.asyncio
async def test_invalid_extension():
    file = UploadFile(
        filename="invoice.txt",
        file=BytesIO(b"%PDF-1.4"),
        headers={"content-type": "application/pdf"},
    )

    with pytest.raises(HTTPException) as exc_info:
        await validate_pdf_file(file)

    assert exc_info.value.status_code == 400


@pytest.mark.asyncio
async def test_invalid_signature():
    file = UploadFile(
        filename="invoice.pdf",
        file=BytesIO(b"This is not a PDF"),
        headers={"content-type": "application/pdf"},
    )

    with pytest.raises(HTTPException) as exc_info:
        await validate_pdf_file(file)

    assert exc_info.value.status_code == 400


@pytest.mark.asyncio
async def test_file_exceeds_max_size():
    content = b"%PDF-" + (b"A" * (10 * 1024 * 1024))

    file = UploadFile(
        filename="large.pdf",
        file=BytesIO(content),
        headers={"content-type": "application/pdf"},
    )

    with pytest.raises(HTTPException) as exc_info:
        await validate_pdf_file(file)

    assert exc_info.value.status_code == 413
