# Quick Start Guide

Get the Architectural BOM Extractor running in under 5 minutes.

## Prerequisites

- Python 3.10+
- Node.js 18+
- Anthropic API key ([Get one here](https://console.anthropic.com/))

## Step 1: Get Your API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `sk-ant-`)

## Step 2: Backend Setup (2 minutes)

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate it (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and paste your API key
# Replace "your_api_key_here" with your actual key
nano .env  # or use any text editor
```

Your `.env` should look like:
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

## Step 3: Frontend Setup (1 minute)

```bash
# In a new terminal
cd frontend

# Install dependencies
npm install
```

## Step 4: Run Both Servers

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## Step 5: Use the App

1. Open http://localhost:5173 in your browser
2. Drag and drop a PDF with an architectural diagram
3. Wait ~20-30 seconds for analysis
4. Review the extracted bill of materials
5. Export to CSV or JSON

## Alternative: Use the Startup Scripts

From the project root:

```bash
# Terminal 1
./start-backend.sh

# Terminal 2
./start-frontend.sh
```

## Testing Without a PDF

If you don't have an architectural PDF handy, you can test with any PDF file to see how the system works (though results will be better with actual architectural diagrams).

## Troubleshooting

### Backend won't start
- Check that virtual environment is activated
- Verify API key in `.env` is correct
- Make sure port 8000 is available

### Frontend won't start
- Try deleting `node_modules` and running `npm install` again
- Make sure port 5173 is available
- Check that backend is running first

### Analysis fails
- Verify API key has available credits
- Check backend terminal for error messages
- Ensure PDF file is under 25MB

## What's Next?

- Read the full [README.md](README.md) for detailed documentation
- Check the API docs at http://localhost:8000/docs
- Review [backend/README.md](backend/README.md) for backend details
- Review [frontend/README.md](frontend/README.md) for frontend details

## Cost Estimate

- Each PDF analysis: $0.10 - $0.30
- 10 PDFs per day: ~$1-3/day
- 100 PDFs per month: ~$10-30/month

Your actual costs may vary based on PDF complexity.

## Support

For issues:
1. Check backend logs (Terminal 1)
2. Check frontend console (Browser DevTools)
3. Review error messages
4. Check the README troubleshooting sections
