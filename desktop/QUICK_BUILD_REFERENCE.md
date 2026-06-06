# Quick Build Reference
## Insapi Marketing Workspace Installer

---

## 🚀 One-Command Build

```powershell
# From desktop folder - builds everything
yarn dist
```

This runs:
1. Builds React frontend
2. Copies to desktop/web
3. Builds Windows installer

**Output**: `dist/Insapi-Marketing-Workspace-Setup-1.0.0.exe`

---

## 📦 Step-by-Step Build

### 1. Build Frontend
```powershell
cd frontend
yarn install
yarn build
xcopy /E /I build ..\desktop\web
```

### 2. Build Backend (First time only)
```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install pyinstaller
cd ..\desktop
pyinstaller backend.spec --clean
xcopy /E /I dist\insapi-marketing-backend backend-dist
```

### 3. Build Installer
```powershell
cd desktop
yarn install
yarn build:win
```

---

## ⚡ Quick Rebuild (After Changes)

### Frontend changes only:
```powershell
cd frontend && yarn build && xcopy /E /I build ..\desktop\web && cd ..\desktop && yarn build:win
```

### Backend changes only:
```powershell
cd desktop && pyinstaller backend.spec --clean && xcopy /E /I dist\insapi-marketing-backend backend-dist && yarn build:win
```

---

## 📁 Output Location

```
desktop/dist/Insapi-Marketing-Workspace-Setup-1.0.0.exe
```

**Size**: ~150-200 MB  
**Type**: Windows Installer (NSIS)

---

## ✅ Quick Test

```powershell
# Run the installer
.\dist\Insapi-Marketing-Workspace-Setup-1.0.0.exe
```

**What to check**:
- ✅ No terminal windows
- ✅ Progress bar shows
- ✅ Desktop shortcut created
- ✅ App launches successfully

---

## 🐛 Common Issues

### "electron-builder not found"
```powershell
cd desktop
yarn install
```

### "pyinstaller not found"
```powershell
cd backend
.venv\Scripts\activate
pip install pyinstaller
```

### "Cannot find backend-dist"
```powershell
cd desktop
pyinstaller backend.spec --clean
xcopy /E /I dist\insapi-marketing-backend backend-dist
```

---

## 📝 Before Building

- [ ] Update version in `desktop/package.json`
- [ ] Test frontend: `cd frontend && yarn start`
- [ ] Test backend: `cd backend && python -m uvicorn server:app`
- [ ] Clean old builds: `rm -rf desktop/dist`

---

## 🎯 Build Checklist

- [ ] Frontend built successfully
- [ ] Backend compiled to .exe
- [ ] Backend copied to backend-dist/
- [ ] Installer created in dist/
- [ ] Installer runs without errors
- [ ] No console windows appear
- [ ] Shortcuts created properly
- [ ] App launches and works

---

## 📞 Need Help?

See full guides:
- **`BUILD_GUIDE.md`** - Complete instructions
- **`INSTALLATION_GUIDE.md`** - For end users
- **`PROFESSIONAL_INSTALLER_SUMMARY.md`** - Overview

---

**Quick Ref Version**: 1.0  
**Last Updated**: May 25, 2026
