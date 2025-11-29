from pydantic import BaseModel
from typing import Optional
from .bom import BillOfMaterials

class UploadResponse(BaseModel):
    """Response after uploading a PDF file."""
    file_id: str
    filename: str
    size_bytes: int
    message: str

class AnalyzeResponse(BaseModel):
    """Response after analyzing a PDF for BOM extraction."""
    file_id: str
    filename: str
    bill_of_materials: BillOfMaterials
    processing_time_seconds: float
    success: bool = True
    error: Optional[str] = None
