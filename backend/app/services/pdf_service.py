import os
import json
from pathlib import Path
from fastapi import UploadFile, HTTPException
from app.config import get_settings
from app.utils import save_upload_file, calculate_file_hash, validate_pdf

settings = get_settings()

class PDFService:
    """Service for handling PDF file operations."""

    def __init__(self):
        self.upload_dir = Path(settings.upload_dir)
        self.processed_dir = Path(settings.processed_dir)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)

    async def save_pdf(self, upload_file: UploadFile) -> tuple[str, str, int]:
        """
        Save uploaded PDF file.

        Returns:
            Tuple of (file_id, file_path, file_size_bytes)
        """
        # Validate file type
        if not upload_file.content_type == "application/pdf":
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type. Expected PDF, got {upload_file.content_type}"
            )

        # Save to temporary location first
        temp_path = self.upload_dir / f"temp_{upload_file.filename}"
        file_size = await save_upload_file(upload_file, str(temp_path))

        # Validate size
        if file_size > settings.max_upload_size_bytes:
            temp_path.unlink()
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size is {settings.max_upload_size_mb}MB"
            )

        # Validate PDF format
        if not validate_pdf(str(temp_path)):
            temp_path.unlink()
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file format"
            )

        # Calculate hash and rename file
        file_hash = await calculate_file_hash(str(temp_path))
        final_path = self.upload_dir / f"{file_hash}.pdf"

        # Move to final location
        temp_path.rename(final_path)

        return file_hash, str(final_path), file_size

    def get_pdf_path(self, file_id: str) -> str:
        """Get the file path for a given file ID."""
        file_path = self.upload_dir / f"{file_id}.pdf"
        if not file_path.exists():
            raise HTTPException(status_code=404, detail="File not found")
        return str(file_path)

    async def get_cached_result(self, file_id: str) -> dict | None:
        """Get cached BOM result if it exists."""
        import aiofiles
        cache_path = self.processed_dir / f"{file_id}.json"
        if cache_path.exists():
            try:
                async with aiofiles.open(cache_path, 'r') as f:
                    content = await f.read()
                    return json.loads(content)
            except Exception:
                return None
        return None

    async def cache_result(self, file_id: str, result: dict):
        """Cache BOM extraction result."""
        import aiofiles
        cache_path = self.processed_dir / f"{file_id}.json"
        async with aiofiles.open(cache_path, 'w') as f:
            await f.write(json.dumps(result, indent=2))
