# Setup Fixes Applied

This document tracks the fixes applied to resolve initial setup issues.

## Issue 1: Backend - Anthropic SDK httpx Compatibility Error

**Error:**
```
TypeError: Client.__init__() got an unexpected keyword argument 'proxies'
```

**Root Cause:**
The Anthropic SDK was trying to pass a `proxies` argument to httpx's `Client.__init__()`, but newer versions of httpx removed this parameter.

**Fix Applied:**
Updated `backend/requirements.txt` to use compatible versions:
- `httpx==0.27.2` (explicit version for compatibility)
- `fastapi==0.115.0` (updated)
- `uvicorn==0.32.0` (updated)
- `pydantic==2.10.3` (updated)
- `aiofiles==24.1.0` (updated)

Also fixed async file operations in `backend/app/services/pdf_service.py`:
- Changed `open()` to `aiofiles.open()`
- Added proper `await` keywords

**Verification:**
```bash
cd backend
source venv/bin/activate
pip install --upgrade -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
# Should start without errors
```

## Issue 2: Frontend - TailwindCSS v4 PostCSS Plugin Error

**Error:**
```
[postcss] It looks like you're trying to use `tailwindcss` directly as a PostCSS plugin.
The PostCSS plugin has moved to a separate package...
```

**Root Cause:**
TailwindCSS v4 changed its PostCSS integration and requires `@tailwindcss/postcss` instead of using the package directly as a plugin.

**Fix Applied:**
Downgraded to TailwindCSS v3 (stable version):
```bash
npm uninstall tailwindcss postcss autoprefixer
npm install -D tailwindcss@3.4.17 postcss@8.4.49 autoprefixer@10.4.20
```

**Verification:**
```bash
cd frontend
npm run dev
# Should start without PostCSS errors
```

## Issue 3: Frontend - TypeScript Module Export Error

**Error:**
```
Uncaught SyntaxError: The requested module '/src/types/bom.ts' does not provide an export named 'BOMItem'
```

**Root Cause:**
The `verbatimModuleSyntax: true` option in TypeScript 5.9+ is very strict about module imports/exports and can cause issues with Vite's module resolution.

**Fix Applied:**
Updated `frontend/tsconfig.app.json`:
- Removed `verbatimModuleSyntax: true`
- Added `isolatedModules: true` (more compatible with Vite)
- Removed `erasableSyntaxOnly` and `noUncheckedSideEffectImports` (too strict for MVP)

**Additional Steps if Error Persists:**
```bash
cd frontend
rm -rf node_modules/.vite  # Clear Vite cache
npm run dev
# Then hard refresh browser (Ctrl+Shift+R)
```

## Current Stable Versions

### Backend
- Python: 3.10+
- FastAPI: 0.115.0
- Uvicorn: 0.32.0
- Anthropic: 0.39.0
- httpx: 0.27.2
- Pydantic: 2.10.3

### Frontend
- Node: 18+
- React: 19.2.0
- Vite: 7.2.4
- TailwindCSS: 3.4.17
- TypeScript: 5.9.3

## Testing the Setup

After applying these fixes:

1. **Backend:**
   ```bash
   cd backend
   source venv/bin/activate
   pip install -r requirements.txt
   python -m uvicorn app.main:app --reload
   ```
   Should see: `Uvicorn running on http://0.0.0.0:8000`

2. **Frontend:**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
   Should see: `VITE v7.2.4 ready` with no PostCSS errors

3. **Test the API:**
   Visit http://localhost:8000/docs for Swagger documentation

4. **Test the UI:**
   Visit http://localhost:5173 for the application

## Future Considerations

- TailwindCSS v4 may be adopted in the future when it's more stable
- Consider using Docker for easier deployment with locked dependencies
- Pin all dependency versions for production use
