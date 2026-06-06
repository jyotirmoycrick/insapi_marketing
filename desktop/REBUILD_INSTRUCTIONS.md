# Rebuild Instructions - Fix Applied

## Issues Fixed

1. ✅ **Python encodings error** - Added missing encodings modules to PyInstaller
2. ✅ **Desktop shortcut not created** - Fixed NSIS script to use correct variables
3. ✅ **Professional error messages** - Improved error dialog with helpful instructions

---

## Complete Rebuild Steps

### Step 1: Clean Previous Build
```powershell
# Remove old backend build
Remove-Item -Recurse -Force desktop\dist\insapi-marketing-backend -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force desktop\backend-dist -ErrorAction SilentlyContinue

# Remove old installer
Remove-Item -Recurse -Force desktop\dist -ErrorAction SilentlyContinue
```

### Step 2: Rebuild Backend (IMPORTANT)
```powershell
cd backend

# Activate virtual environment
.venv\Scripts\activate

# Rebuild backend with new spec
cd ..\desktop
pyinstaller backend.spec --clean

# Copy to backend-dist
xcopy /E /I dist\insapi-marketing-backend backend-dist
```

### Step 3: Rebuild Installer
```powershell
# Still in desktop folder
yarn build:win
```

### Step 4: Test Installation
```powershell
# Run the new installer
.\dist\Insapi-Marketing-Workspace-Setup-1.0.0.exe
```

---

## What to Verify After Installation

### ✅ Desktop Shortcut
- [ ] Shortcut appears on desktop
- [ ] Named "Insapi Marketing Workspace"
- [ ] Icon displays correctly
- [ ] Double-click launches app

### ✅ Application Launch
- [ ] App starts without errors
- [ ] No "Failed to import encodings" error
- [ ] Backend runs silently (no console)
- [ ] Dashboard loads properly

### ✅ Start Menu
- [ ] "Insapi Marketing" folder exists
- [ ] Launch shortcut works
- [ ] Uninstall shortcut present

---

## If You Still See Errors

### "Failed to import encodings module"

**This means the backend wasn't rebuilt.** You MUST rebuild the backend:

```powershell
cd desktop
pyinstaller backend.spec --clean
xcopy /E /I dist\insapi-marketing-backend backend-dist
yarn build:win
```

### Desktop Shortcut Still Missing

**Check if installer was rebuilt after fixing installer.nsh:**

```powershell
cd desktop
yarn build:win
```

---

## Quick Rebuild Command (All-in-One)

```powershell
# From desktop folder
pyinstaller backend.spec --clean ; xcopy /E /I dist\insapi-marketing-backend backend-dist ; yarn build:win
```

---

## Verification Checklist

After rebuilding and installing:

- [ ] No Python errors on startup
- [ ] Desktop shortcut created
- [ ] Start Menu shortcuts created
- [ ] App launches successfully
- [ ] Backend runs silently
- [ ] All features work

---

**Last Updated**: May 25, 2026  
**Status**: Fixes Applied - Rebuild Required
