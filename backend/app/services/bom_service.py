import time
from app.services.pdf_service import PDFService
from app.services.llm_service import LLMService
from app.models import BillOfMaterials, AnalyzeResponse

class BOMService:
    """Service for extracting bill of materials from PDFs."""

    def __init__(self):
        self.pdf_service = PDFService()
        self.llm_service = LLMService()

    async def analyze_pdf(self, file_id: str, filename: str) -> AnalyzeResponse:
        """
        Analyze a PDF and extract bill of materials.

        Args:
            file_id: The unique file identifier (hash)
            filename: Original filename

        Returns:
            AnalyzeResponse with extracted BOM data
        """
        start_time = time.time()

        try:
            # Check cache first
            cached_result = await self.pdf_service.get_cached_result(file_id)
            if cached_result:
                processing_time = time.time() - start_time
                return AnalyzeResponse(
                    file_id=file_id,
                    filename=filename,
                    bill_of_materials=BillOfMaterials(**cached_result),
                    processing_time_seconds=processing_time,
                    success=True
                )

            # Get PDF path
            pdf_path = self.pdf_service.get_pdf_path(file_id)

            # Extract BOM using LLM
            bom_data = await self.llm_service.extract_bom(pdf_path)

            # Validate and create BOM object
            bill_of_materials = BillOfMaterials(**bom_data)

            # Cache the result
            await self.pdf_service.cache_result(file_id, bom_data)

            processing_time = time.time() - start_time

            return AnalyzeResponse(
                file_id=file_id,
                filename=filename,
                bill_of_materials=bill_of_materials,
                processing_time_seconds=processing_time,
                success=True
            )

        except Exception as e:
            processing_time = time.time() - start_time
            # Return error response with empty BOM
            return AnalyzeResponse(
                file_id=file_id,
                filename=filename,
                bill_of_materials=BillOfMaterials(
                    project_info={},
                    bill_of_materials=[],
                    notes=[f"Error during analysis: {str(e)}"],
                    confidence_score=0.0
                ),
                processing_time_seconds=processing_time,
                success=False,
                error=str(e)
            )
