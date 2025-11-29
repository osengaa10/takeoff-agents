# Frontend - Architectural BOM Extractor

React + TypeScript frontend for the Architectural BOM Extractor.

## Setup

### 1. Install Dependencies

```bash
npm install
```

### 2. Run Development Server

```bash
npm run dev

# Or use the startup script from project root
cd ..
./start-frontend.sh
```

The app will be available at http://localhost:5173

## Build for Production

```bash
npm run build
npm run preview  # Preview production build
```

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── FileUpload.tsx    # Drag & drop upload
│   │   └── BOMTable.tsx      # Results display
│   ├── services/
│   │   └── api.ts            # Backend API client
│   ├── types/
│   │   └── bom.ts            # TypeScript interfaces
│   ├── App.tsx               # Main application
│   ├── main.tsx              # Entry point
│   └── index.css             # Global styles
├── public/
├── package.json
├── tsconfig.json
├── vite.config.ts
└── tailwind.config.js
```

## Features

### File Upload
- Drag and drop interface
- File type validation (PDF only)
- Size limit (25MB)
- Upload progress indication

### Results Display
- Project information card
- Sortable BOM table
- Confidence score indicator
- Export to CSV/JSON

### Error Handling
- User-friendly error messages
- Network error handling
- Validation feedback

## Configuration

### API Endpoint

The backend API URL is configured in `src/services/api.ts`:

```typescript
const API_BASE_URL = 'http://localhost:8000';
```

For production, update this to your production API URL.

### Vite Configuration

Server settings in `vite.config.ts`:

```typescript
export default defineConfig({
  server: {
    port: 5173,
    host: true,
  },
});
```

## Development

### Code Style

The project uses:
- ESLint for linting
- TypeScript for type safety
- Prettier (recommended)

### Type Safety

All API responses are typed. See `src/types/bom.ts` for interfaces.

## Dependencies

### Core
- **React** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool

### UI
- **TailwindCSS** - Styling
- **react-dropzone** - File upload

### HTTP
- **axios** - API client

## Troubleshooting

### Port Already in Use
Change the port in `vite.config.ts` or kill the process using port 5173:
```bash
lsof -ti:5173 | xargs kill -9
```

### API Connection Failed
- Ensure backend is running on port 8000
- Check CORS settings in backend
- Verify API_BASE_URL in `src/services/api.ts`

### Build Errors
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```
