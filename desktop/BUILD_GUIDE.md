# Professional Installer Build Guide
## Insapi Marketing Workspace

This guide explains how to build a professional Windows installer with a polished UI, progress bars, and proper shortcuts.

---

## 🎯 What You Get

The installer provides a **professional installation experience**:

✅ **Modern UI** - Clean, branded installer interface  
✅ **Progress Bars** - Visual feedback showing installation progress  
✅ **No Terminal Windows** - Silent backend installation  
✅ **Desktop Shortcut** - Automatically created after installation  
✅ **Start Menu Entry** - Organized under "Insapi Marketing"  
✅ **Uninstaller** - Clean removal with uninstall shortcut  
✅ **License Agreement** - Professional EULA display  
✅ **Custom Install Location** - User can choose where to install  
✅ **Add/Remove Programs** - Properly registered in Windows  
✅ **Run After Install** - Option to launch immediately  

---

## 📋 Prerequisites

### Required Software (One-time setup on Windows)

1. **Node.js 20 LTS** with **Yarn**
   ```powershell
   # Download from: https://nodejs.org/
   # Then install Yarn globally:
   npm install -g yarn
   ```

2. **Python 3.11+**
   ```powershell
   # Download from: https://www.python.org/downloads/
   # Make sure to check "Add Python to PATH" during installation
   ```

3. **Visual Studio Build Tools** (for native modules)
   ```powershell
   # Download from: https://visualstudio.microsoft.com/downloads/
   # Install "Desktop development with C++" workload
   # OR use: npm install --global windows-build-tools
   ```

---

## 🚀 Building the Installer

### Option 1: Complete Build (Recommended)

This builds everything from scratch:

```powershell
# 1. Navigate to project root
cd path\to\your\project

# 2. Build the React frontend
cd frontend
yarn install
yarn build

# 3. Copy frontend build to desktop folder
xcopy /E /I build ..\desktop\web

# 4. Build the Python backend executable
cd ..\backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install pyinstaller

# 5. Create backend executable
cd ..\desktop
pyinstaller backend.spec --clean

# 6. Copy backend to distribution folder
xcopy /E /I dist\insapi-marketing-backend backend-dist

# 7. Build the Windows installer
yarn install
yarn build:win
```

**Output**: `desktop/dist/Insapi-Marketing-Workspace-Setup-1.0.0.exe`

---

### Option 2: Quick Rebuild (After code changes)

If you've already built once and only changed frontend code:

```powershell
cd frontend
yarn build
xcopy /E /I build ..\desktop\web
cd ..\desktop
yarn build:win
```

If you only changed backend code:

```powershell
cd backend
.venv\Scripts\activate
cd ..\desktop
pyinstaller backend.spec --clean
xcopy /E /I dist\insapi-marketing-backend backend-dist
yarn build:win
```

---

### Option 3: Portable Version (No installer)

Build a portable .exe that doesn't require installation:

```powershell
cd desktop
yarn build:portable
```

**Output**: `desktop/dist/Insapi-Marketing-Workspace-Portable-1.0.0.exe`

---

## 🎨 Installer Features Explained

### 1. **Welcome Screen**
- Shows Insapi Marketing branding
- Displays welcome message
- License agreement (EULA)

### 2. **Installation Location**
- Default: `C:\Users\[Username]\AppData\Local\Programs\insapi-marketing-workspace-desktop`
- User can change location via "Browse" button
- Shows required disk space

### 3. **Progress Screen**
- Real-time progress bar (0-100%)
- Shows current file being installed
- Displays installation status messages
- No terminal windows or command prompts

### 4. **Completion Screen**
- Success message
- Checkbox: "Run Insapi Marketing Workspace"
- Finish button to close installer

### 5. **Shortcuts Created**
- **Desktop**: `Insapi Marketing Workspace.lnk`
- **Start Menu**: `Insapi Marketing\Insapi Marketing Workspace.lnk`
- **Start Menu**: `Insapi Marketing\Uninstall.lnk`

### 6. **Registry Entries**
- Registered in Add/Remove Programs
- Version information stored
- Uninstaller registered
- Publisher information

---

## 🔧 Customization Options

### Change Installer Appearance

Edit `desktop/installer.nsh` to customize:

```nsis
; Change branding text
BrandingText "Your Custom Text"

; Modify welcome message
MessageBox MB_ICONINFORMATION "Your custom welcome message"
```

### Change Version Number

Edit `desktop/package.json`:

```json
{
  "version": "1.0.0"  // Change this
}
```

### Change App Icon

Replace `desktop/assets/icon.ico` with your custom icon:
- Format: .ico file
- Recommended sizes: 16x16, 32x32, 48x48, 256x256
- Use tools like: https://icoconvert.com/

### Modify License Agreement

Edit `desktop/LICENSE.txt` with your terms.

---

## 📦 Distribution

### File to Distribute

After building, distribute this file:
```
desktop/dist/Insapi-Marketing-Workspace-Setup-1.0.0.exe
```

**File size**: ~150-200 MB (includes everything)

### What's Included

The installer contains:
- ✅ Electron application
- ✅ React frontend (pre-built)
- ✅ Python backend (compiled to .exe)
- ✅ SQLite database engine
- ✅ All dependencies
- ✅ Application icons
- ✅ Fonts and assets

**No additional software needed** - completely self-contained!

---

## 🧪 Testing the Installer

### Before Distribution

1. **Test on Clean Windows Machine**
   - Use a VM or fresh Windows installation
   - Verify no Python/Node.js required
   - Check all shortcuts work

2. **Test Installation Paths**
   - Default location
   - Custom location (e.g., D:\Programs)
   - Path with spaces (e.g., C:\My Programs)

3. **Test Uninstallation**
   - Use Windows Settings > Apps
   - Use Start Menu uninstaller
   - Verify clean removal

4. **Test Shortcuts**
   - Desktop shortcut launches app
   - Start Menu shortcut works
   - Icons display correctly

5. **Test Application**
   - Create invoice
   - Generate PDF
   - Check database persistence
   - Verify all features work

---

## 🐛 Troubleshooting

### Build Errors

**Error**: `electron-builder not found`
```powershell
cd desktop
yarn install
```

**Error**: `pyinstaller not found`
```powershell
cd backend
.venv\Scripts\activate
pip install pyinstaller
```

**Error**: `NSIS error: Can't load installer.nsh`
- Ensure `desktop/installer.nsh` exists
- Check file encoding (should be UTF-8)

### Installer Issues

**Installer shows terminal windows**
- This shouldn't happen with current config
- Check `backend.spec` has `console=False`

**Shortcuts not created**
- Check `installer.nsh` macros
- Verify `createDesktopShortcut: "always"` in package.json

**App doesn't start after install**
- Check backend executable exists in `backend-dist/`
- Verify `main.js` can find backend path
- Check Windows Event Viewer for errors

---

## 🚢 GitHub Actions (Automated Builds)

Create `.github/workflows/build-installer.yml`:

```yaml
name: Build Windows Installer

on:
  push:
    tags:
      - 'v*'

jobs:
  build:
    runs-on: windows-latest
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
      
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Build Frontend
        run: |
          cd frontend
          yarn install
          yarn build
          xcopy /E /I build ..\desktop\web
      
      - name: Build Backend
        run: |
          cd backend
          pip install -r requirements.txt
          pip install pyinstaller
          cd ..\desktop
          pyinstaller backend.spec --clean
          xcopy /E /I dist\insapi-marketing-backend backend-dist
      
      - name: Build Installer
        run: |
          cd desktop
          yarn install
          yarn build:win
      
      - name: Upload Installer
        uses: actions/upload-artifact@v4
        with:
          name: installer
          path: desktop/dist/*.exe
      
      - name: Create Release
        uses: softprops/action-gh-release@v2
        with:
          files: desktop/dist/*.exe
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

**Usage**: Push a tag to trigger build
```powershell
git tag v1.0.0
git push origin v1.0.0
```

---

## 📊 Installer Specifications

| Feature | Value |
|---------|-------|
| Installer Type | NSIS (Nullsoft Scriptable Install System) |
| UI Style | Modern, Wizard-based |
| Progress Display | Real-time progress bar with percentage |
| User Interaction | GUI-based, no terminal windows |
| Installation Mode | Per-user (no admin required) |
| Shortcuts | Desktop + Start Menu |
| Uninstaller | Included with clean removal |
| Registry | Properly registered in Windows |
| File Size | ~150-200 MB (self-contained) |
| Compression | LZMA (high compression) |

---

## ✅ Checklist Before Distribution

- [ ] Version number updated in `package.json`
- [ ] License agreement reviewed in `LICENSE.txt`
- [ ] Icon file is professional quality
- [ ] Tested on clean Windows machine
- [ ] All shortcuts work correctly
- [ ] Uninstaller removes everything cleanly
- [ ] Application launches and works properly
- [ ] No terminal windows appear during use
- [ ] Database persists between sessions
- [ ] PDF generation works
- [ ] File size is reasonable (<250 MB)

---

## 📞 Support

For build issues or questions:
- Check this guide first
- Review `desktop/README.md`
- Check GitHub Issues
- Contact: support@insapimarketing.com

---

**Last Updated**: May 25, 2026  
**Version**: 1.0.0  
**Build System**: Electron Builder + NSIS
