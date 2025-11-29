import hashlib
import aiofiles
import os
from pathlib import Path
from typing import BinaryIO
from fastapi import UploadFile

async def calculate_file_hash(file_path: str) -> str:
    """Calculate SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()
    async with aiofiles.open(file_path, "rb") as f:
        while chunk := await f.read(8192):
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()

async def save_upload_file(upload_file: UploadFile, destination: str) -> int:
    """
    Save an uploaded file to disk using streaming.

    Returns:
        The total number of bytes written.
    """
    os.makedirs(os.path.dirname(destination), exist_ok=True)

    total_bytes = 0
    async with aiofiles.open(destination, 'wb') as f:
        while chunk := await upload_file.read(1024 * 1024):  # 1MB chunks
            await f.write(chunk)
            total_bytes += len(chunk)

    return total_bytes

def validate_pdf(file_path: str) -> bool:
    """
    Validate that a file is a valid PDF by checking the header.

    Returns:
        True if valid PDF, False otherwise.
    """
    try:
        with open(file_path, 'rb') as f:
            header = f.read(4)
            return header == b'%PDF'
    except Exception:
        return False

async def cleanup_old_files(directory: str, max_age_hours: int = 24):
    """Remove files older than max_age_hours from directory."""
    import time
    current_time = time.time()
    max_age_seconds = max_age_hours * 3600

    path = Path(directory)
    if not path.exists():
        return

    for file_path in path.iterdir():
        if file_path.is_file():
            file_age = current_time - file_path.stat().st_mtime
            if file_age > max_age_seconds:
                try:
                    file_path.unlink()
                except Exception:
                    pass  # Ignore errors during cleanup
