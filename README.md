# Architectural BOM Extractor

An AI-powered MVP solution for extracting Bill of Materials (BOM) from architectural PDF diagrams using Anthropic's Claude API.

> **Status:** ✅ Tested and working! See [SETUP_FIXES.md](SETUP_FIXES.md) for resolved setup issues.

## Features

- Upload PDF files up to 25MB containing architectural diagrams
- AI-powered extraction of bill of materials using Claude 3.5 Sonnet
- Automatic categorization and quantity detection
- Export results to CSV or JSON
- Local file storage (no external services required)
- Simple single API key setup

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React + TypeScript + Vite + TailwindCSS
- **AI**: Anthropic Claude 3.5 Sonnet (with native PDF support)

## Prerequisites

- Python 3.10 or higher
- Node.js 18 or higher
- Anthropic API key ([Get one here](https://console.anthropic.com/))

## Quick Start

### 1. Clone and Setup

```bash
cd takeoff-agents
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from example
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=your_api_key_here
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install
```

### 4. Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # On Linux/Mac
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

The application will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Usage

1. Open the frontend at http://localhost:5173
2. Drag and drop a PDF file containing an architectural diagram
3. Wait 15-30 seconds for AI analysis
4. Review the extracted bill of materials
5. Export to CSV or JSON as needed

## Project Structure

```
takeoff-agents/
├── backend/
│   ├── app/
│   │   ├── api/routes/       # API endpoints
│   │   ├── services/         # Business logic
│   │   ├── models/           # Pydantic models
│   │   ├── utils/            # Utilities
│   │   └── main.py           # FastAPI application
│   ├── data/                 # Local file storage
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── services/         # API client
│   │   ├── types/            # TypeScript types
│   │   └── App.tsx           # Main app component
│   └── package.json
└── README.md
```

## API Endpoints

### POST /api/upload
Upload a PDF file for analysis.

**Request:**
- Content-Type: multipart/form-data
- Body: PDF file

**Response:**
```json
{
  "file_id": "abc123...",
  "filename": "floor_plan.pdf",
  "size_bytes": 1234567,
  "message": "File uploaded successfully"
}
```

### POST /api/analyze
Analyze a previously uploaded PDF.

**Request:**
```json
{
  "file_id": "abc123...",
  "filename": "floor_plan.pdf"
}
```

**Response:**
```json
{
  "file_id": "abc123...",
  "filename": "floor_plan.pdf",
  "bill_of_materials": {
    "project_info": {
      "title": "...",
      "drawing_number": "...",
      ...
    },
    "bill_of_materials": [
      {
        "item_number": "1",
        "category": "Structural",
        "description": "...",
        "quantity": 10,
        "unit": "EA",
        ...
      }
    ],
    "confidence_score": 0.85
  },
  "processing_time_seconds": 23.45,
  "success": true
}
```

## Configuration

### Backend (.env)

```env
ANTHROPIC_API_KEY=your_api_key_here
MAX_UPLOAD_SIZE_MB=25
UPLOAD_DIR=./data/uploads
PROCESSED_DIR=./data/processed
HOST=0.0.0.0
PORT=8000
```

### Features

- **Caching**: Results are cached based on file hash to avoid reprocessing
- **File Validation**: PDFs are validated before processing
- **Error Handling**: Comprehensive error messages for debugging
- **CORS**: Configured for local development

## Costs

Using Anthropic Claude 3.5 Sonnet:
- Input: ~$3 per million tokens
- Output: ~$15 per million tokens
- Typical cost per PDF: $0.10-0.30
- Monthly cost (10 PDFs/day): ~$30-90

## Limitations (MVP)

- Single file upload at a time
- Local file storage only
- No user authentication
- No database (results cached as JSON files)
- No background job processing (synchronous API calls)

## Future Enhancements

- Batch processing multiple PDFs
- User accounts and project management
- Database integration (PostgreSQL)
- Background job queue (Celery/Redis)
- PDF preview in browser
- Edit and correct extracted items
- Historical analysis tracking
- Advanced filtering and search

## Troubleshooting

### Backend won't start
- Ensure Python virtual environment is activated
- Check that .env file has valid ANTHROPIC_API_KEY
- Verify port 8000 is not in use

### Frontend won't start
- Run `npm install` in frontend directory
- Check that port 5173 is not in use
- Clear node_modules and reinstall if needed

### Analysis fails
- Verify API key is correct and has credits
- Check PDF file is valid and under 25MB
- Review backend logs for detailed error messages
- Ensure PDF contains actual architectural content

### CORS errors
- Ensure backend is running on port 8000
- Frontend should be on port 5173
- Check CORS settings in backend/app/config.py

## License

MIT

## Support

For issues, please check:
1. Backend logs (terminal running uvicorn)
2. Frontend console (browser developer tools)
3. API documentation at http://localhost:8000/docs
