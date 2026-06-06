# Logo Integration Summary

## Changes Made

### 1. **Fixed Backend Connection Issue** ✅
The dashboard was stuck on loading because the frontend couldn't reach the backend.

**Root Cause:**
- `frontend/src/lib/api.js` was using `process.env.REACT_APP_BACKEND_URL` which was undefined
- No `.env` files existed to define the backend URL

**Solution:**
- Created `.env`, `.env.development`, and `.env.production` files with `REACT_APP_BACKEND_URL=http://127.0.0.1:51808`
- Updated `frontend/src/lib/api.js` to use fallback logic:
  1. Check for Electron-injected URL (`window.webdesert.backendUrl`)
  2. Fall back to environment variable
  3. Default to `http://127.0.0.1:51808`
- Updated `desktop/preload.js` to inject backend URL for Electron app

### 2. **Logo Integration** ✅

#### Files Copied:
- `desktop/assets/icon.png` → `frontend/public/icon.png`
- `desktop/assets/icon.png` → `backend/assets/logo.png`
- `desktop/assets/icon.png` → `desktop/web/icon.png`

#### Components Updated:

**Sidebar** (`frontend/src/components/Sidebar.jsx`)
- Updated `LOGO_URL` from `/logo.png` to `/icon.png`
- Logo displays in sidebar header with company name

**Dashboard** (`frontend/src/pages/Dashboard.jsx`)
- Added logo next to "New Invoice" button in page header
- Logo size: 40x40px

**Settings** (`frontend/src/pages/Settings.jsx`)
- Updated logo preview to use `/icon.png` as fallback
- Added placeholder text for logo URL input

**Invoice Editor** (`frontend/src/pages/InvoiceEditor.jsx`)
- Updated invoice preview to always show logo (with `/icon.png` fallback)
- Logo displays in invoice header (12x12 size)

**PDF Invoices** (`backend/pdf_service.py`)
- Already had logo support via `backend/assets/logo.png`
- Logo now displays in generated PDF invoices (36x36 points)

**HTML Head** (`frontend/public/index.html`)
- Added favicon link: `<link rel="icon" href="%PUBLIC_URL%/icon.png" />`
- Added apple-touch-icon for iOS devices

## Logo Locations

The logo now appears in:
1. ✅ **Sidebar** - Top left with company name
2. ✅ **Dashboard** - Page header next to action button
3. ✅ **Settings** - Organization section with logo URL input
4. ✅ **Invoice Editor** - Live preview of invoice
5. ✅ **PDF Invoices** - Generated PDF documents
6. ✅ **Browser Tab** - Favicon
7. ✅ **Desktop App** - Window icon (already configured in Electron)

## Testing

To test the changes:

1. **Start Backend:**
   ```bash
   cd backend
   python -m uvicorn server:app --host 127.0.0.1 --port 51808
   ```

2. **Start Frontend:**
   ```bash
   cd frontend
   yarn start
   ```

3. **Or run Desktop App:**
   ```bash
   cd desktop
   yarn start
   ```

## Next Steps

If you want to rebuild the desktop app with the new logo:

```bash
# 1. Rebuild frontend
cd frontend
yarn build
xcopy /E /I build ..\desktop\web

# 2. Rebuild desktop app
cd ..\desktop
yarn dist
```

## Notes

- The logo is automatically used as a fallback if no custom logo URL is set in Settings
- Users can override the logo by setting a custom URL in Settings → Organisation → Logo URL
- The logo in PDFs is read from `backend/assets/logo.png`
- All logo references use `object-contain` to maintain aspect ratio
