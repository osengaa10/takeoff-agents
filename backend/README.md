# Backend - Architectural BOM Extractor

FastAPI backend for extracting bill of materials from architectural PDFs using Claude AI.

## Setup

### 1. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# OR
venv\Scripts\activate  # On Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:

```env
ANTHROPIC_API_KEY=sk-ant-...your-key-here...
```

### 4. Run the Server

```bash
# Development mode with auto-reload
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or use the startup script from project root
cd ..
./start-backend.sh
```

The API will be available at:
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

## API Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

### Upload PDF
```bash
curl -X POST http://localhost:8000/api/upload \
  -F "file=@path/to/diagram.pdf"
```

Response:
```json
{
  "file_id": "abc123...",
  "filename": "diagram.pdf",
  "size_bytes": 1234567,
  "message": "File uploaded successfully"
}
```

### Analyze PDF
```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "file_id": "abc123...",
    "filename": "diagram.pdf"
  }'
```

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── upload.py      # File upload endpoint
│   │       └── analyze.py     # BOM analysis endpoint
│   ├── services/
│   │   ├── pdf_service.py     # PDF file handling
│   │   ├── llm_service.py     # Claude API integration
│   │   └── bom_service.py     # BOM extraction orchestration
│   ├── models/
│   │   ├── bom.py             # BOM data models
│   │   └── requests.py        # API request/response models
│   ├── utils/
│   │   └── file_utils.py      # File utilities
│   ├── config.py              # Settings management
│   └── main.py                # FastAPI application
├── data/
│   ├── uploads/               # Uploaded PDFs
│   └── processed/             # Cached results
├── requirements.txt
└── .env
```

## Configuration

All settings are in `app/config.py` and can be overridden via environment variables:

- `ANTHROPIC_API_KEY` - Your Anthropic API key (required)
- `MAX_UPLOAD_SIZE_MB` - Maximum PDF size in MB (default: 25)
- `UPLOAD_DIR` - Directory for uploaded files (default: ./data/uploads)
- `PROCESSED_DIR` - Directory for cached results (default: ./data/processed)
- `HOST` - Server host (default: 0.0.0.0)
- `PORT` - Server port (default: 8000)

## Features

### Caching
Results are cached based on file SHA-256 hash. If the same PDF is uploaded again, the cached result is returned immediately.

### File Validation
- Checks file type is PDF
- Validates file size
- Verifies PDF format (magic bytes)

### Error Handling
- Comprehensive error messages
- HTTP status codes
- Validation errors with details

## Development

### Running Tests
```bash
pytest tests/
```

### Code Style
```bash
# Format code
black app/

# Lint
flake8 app/
```

## Troubleshooting

### Import Errors
Make sure virtual environment is activated and dependencies are installed:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### API Key Issues
- Verify key is correct in `.env`
- Check key has available credits
- Ensure no extra spaces or quotes in `.env`

### File Upload Fails
- Check file size is under 25MB
- Verify file is a valid PDF
- Check disk space in `data/uploads/`

### Claude API Errors
- Review rate limits
- Check API key permissions
- Verify model name is correct

## Dependencies

- **FastAPI** - Modern web framework
- **Uvicorn** - ASGI server
- **Anthropic** - Claude API client
- **Pydantic** - Data validation
- **PyPDF2** - PDF validation
- **aiofiles** - Async file operations
