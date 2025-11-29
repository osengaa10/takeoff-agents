# Troubleshooting Guide

Common issues and their solutions for the Architectural BOM Extractor.

## Setup Issues

### Issue 1: Backend - httpx Compatibility Error

**Symptom:**
```
TypeError: Client.__init__() got an unexpected keyword argument 'proxies'
```

**Solution:**
```bash
cd backend
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

The `requirements.txt` has been updated with compatible versions.

---

### Issue 2: Frontend - TailwindCSS PostCSS Error

**Symptom:**
```
[postcss] It looks like you're trying to use `tailwindcss` directly as a PostCSS plugin
```

**Solution:**
```bash
cd frontend
npm uninstall tailwindcss postcss autoprefixer
npm install -D tailwindcss@3.4.17 postcss@8.4.49 autoprefixer@10.4.20
```

This downgrades to TailwindCSS v3 which has stable PostCSS support.

---

### Issue 3: Frontend - TypeScript Module Export Error

**Symptom:**
```
Uncaught SyntaxError: The requested module '/src/types/bom.ts' does not provide an export named 'BOMItem'
```

**Solution:**
The `tsconfig.app.json` has been updated to use `isolatedModules: true` instead of `verbatimModuleSyntax: true`.

If you still see this error:
1. Stop the dev server (Ctrl+C)
2. Clear Vite cache: `rm -rf node_modules/.vite`
3. Restart: `npm run dev`
4. Hard refresh browser: Ctrl+Shift+R (or Cmd+Shift+R on Mac)

---

## Runtime Issues

### Backend won't start

**Check 1: Virtual environment**
```bash
cd backend
source venv/bin/activate  # You should see (venv) in your prompt
```

**Check 2: Environment variables**
```bash
cat .env  # Should show ANTHROPIC_API_KEY=sk-ant-...
```

If `.env` doesn't exist:
```bash
cp .env.example .env
nano .env  # Edit and add your API key
```

**Check 3: Port already in use**
```bash
lsof -i :8000  # Check if port 8000 is in use
# If it is, kill the process or use a different port
python -m uvicorn app.main:app --reload --port 8001
```

---

### Frontend won't start

**Check 1: Dependencies installed**
```bash
cd frontend
npm install
```

**Check 2: Port already in use**
Vite will automatically try the next available port if 5173 is in use.

**Check 3: Clear cache**
```bash
rm -rf node_modules/.vite
npm run dev
```

---

### CORS Errors in Browser

**Symptom:**
```
Access to fetch at 'http://localhost:8000/api/upload' from origin 'http://localhost:5173'
has been blocked by CORS policy
```

**Solution:**
Ensure backend is running and check `backend/app/config.py`:
```python
cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
```

If frontend is on a different port (e.g., 5174), you'll need to update this list or restart the backend.

---

### File Upload Fails

**Symptom:**
Error when uploading PDF file.

**Check 1: File size**
- Maximum file size is 25MB
- Check file size: `ls -lh yourfile.pdf`

**Check 2: File type**
- Only PDF files are accepted
- Verify: `file yourfile.pdf` should show "PDF document"

**Check 3: Backend logs**
Check the terminal running the backend for detailed error messages.

---

### Analysis Takes Too Long

**Expected behavior:**
- Analysis should take 15-30 seconds for typical PDFs
- Up to 60 seconds for very complex diagrams

**If it times out:**
1. Check your internet connection
2. Verify API key has credits: https://console.anthropic.com/
3. Check backend logs for errors
4. Try with a smaller/simpler PDF first

---

### No Items Extracted

**Possible causes:**

1. **PDF doesn't contain architectural content**
   - The AI is trained on architectural diagrams
   - Generic PDFs may not yield results

2. **PDF is scanned/image-based**
   - Claude can read both text and images
   - But very low quality scans may not work well

3. **PDF is encrypted or protected**
   - Remove PDF protection first

**To test:**
Try with a known architectural PDF (floor plan, elevation, etc.)

---

## Development Issues

### TypeScript Errors

**Solution:**
```bash
cd frontend
npm run build  # This will show all TypeScript errors
```

Fix any errors before running `npm run dev`.

---

### Hot Reload Not Working

**Frontend:**
```bash
# Restart Vite
# In the terminal running npm run dev, press Ctrl+C
npm run dev
```

**Backend:**
The `--reload` flag should auto-reload. If not:
```bash
# Restart uvicorn
# In the terminal running the backend, press Ctrl+C
python -m uvicorn app.main:app --reload
```

---

## API Issues

### Testing the API Directly

**Health check:**
```bash
curl http://localhost:8000/health
```

**Upload a file:**
```bash
curl -X POST http://localhost:8000/api/upload \
  -F "file=@/path/to/your/diagram.pdf"
```

**Interactive API docs:**
Visit http://localhost:8000/docs

---

## Browser Issues

### Clear Browser Cache

If you see old/cached content:

**Chrome/Edge:**
- Press F12 to open DevTools
- Right-click the refresh button
- Select "Empty Cache and Hard Reload"

**Firefox:**
- Press F12 to open DevTools
- Go to Network tab
- Check "Disable Cache"
- Refresh the page

---

## Logs and Debugging

### Backend Logs

All backend logs appear in the terminal running uvicorn:
```bash
INFO:     127.0.0.1:xxxxx - "POST /api/upload HTTP/1.1" 200 OK
```

For more verbose logging, modify `backend/app/main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Frontend Logs

Open browser DevTools (F12) and check:
- **Console** tab for JavaScript errors
- **Network** tab for API request/response details

---

## Reset Everything

If all else fails, start fresh:

**Backend:**
```bash
cd backend
rm -rf venv data/uploads/* data/processed/*
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Make sure .env has your API key
```

**Frontend:**
```bash
cd frontend
rm -rf node_modules package-lock.json .vite
npm install
```

---

## Getting Help

1. Check backend terminal for error messages
2. Check browser console for frontend errors
3. Review API documentation at http://localhost:8000/docs
4. Check [SETUP_FIXES.md](SETUP_FIXES.md) for known issues
5. Verify all prerequisites are installed (Python 3.10+, Node 18+)

---

## Common Error Messages

| Error | Meaning | Solution |
|-------|---------|----------|
| `EADDRINUSE` | Port already in use | Kill process using the port or use different port |
| `Module not found` | Missing dependency | Run `pip install -r requirements.txt` or `npm install` |
| `API key not found` | Missing/invalid API key | Check `backend/.env` file |
| `File too large` | PDF exceeds 25MB | Compress PDF or split into smaller files |
| `CORS error` | Cross-origin request blocked | Ensure backend is running and CORS is configured |
| `401 Unauthorized` | Invalid API key | Verify API key at https://console.anthropic.com/ |

---

## Performance Tips

1. **Use caching**: Upload the same PDF twice - the second time will be instant (cached)
2. **Optimize PDFs**: Compress PDFs before uploading for faster processing
3. **Close unused tabs**: Free up browser resources
4. **Check network**: Slow internet will slow down API calls

---

## Production Considerations

This is an MVP. For production use:

1. Add authentication/authorization
2. Use a proper database instead of file storage
3. Add rate limiting
4. Implement proper error handling and logging
5. Use environment-specific configs
6. Add monitoring and alerting
7. Consider using Docker for deployment
8. Set up CI/CD pipeline
9. Add automated tests
