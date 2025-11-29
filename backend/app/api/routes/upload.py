from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services import PDFService
from app.models import UploadResponse

router = APIRouter(prefix="/api", tags=["upload"])
pdf_service = PDFService()

@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    """
    Upload a PDF file for analysis.

    Returns the file ID which can be used to analyze the document.
    """
    try:
        file_id, file_path, file_size = await pdf_service.save_pdf(file)

        return UploadResponse(
            file_id=file_id,
            filename=file.filename or "unknown.pdf",
            size_bytes=file_size,
            message="File uploaded successfully"
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error uploading file: {str(e)}")
