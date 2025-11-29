from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services import BOMService
from app.models import AnalyzeResponse

router = APIRouter(prefix="/api", tags=["analyze"])
bom_service = BOMService()

class AnalyzeRequest(BaseModel):
    file_id: str
    filename: str

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_pdf(request: AnalyzeRequest):
    """
    Analyze a previously uploaded PDF to extract bill of materials.

    The file_id should be obtained from the upload endpoint.
    """
    try:
        result = await bom_service.analyze_pdf(request.file_id, request.filename)
        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing PDF: {str(e)}")
