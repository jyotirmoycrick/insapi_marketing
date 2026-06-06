# Insapi Marketing Workspace - Desktop Application
## Professional Windows Installer

---

## 🎯 Overview

This folder contains everything needed to build a **professional Windows installer** for Insapi Marketing Workspace. The installer provides a polished, commercial-grade installation experience with:

✅ **Modern UI** - Professional wizard interface  
✅ **Progress Bars** - Real-time installation feedback  
✅ **Silent Operation** - No terminal windows  
✅ **Automatic Shortcuts** - Desktop + Start Menu  
✅ **Windows Integration** - Proper Add/Remove Programs entry  
✅ **Clean Uninstaller** - Complete removal support  

---

## 📁 Folder Structure

```
desktop/
├── 📄 main.js                    # Electron main process
├── 📄 preload.js                 # Electron preload script
├── 📄 entry.py                   # Backend entry point
├── 📄 package.json               # Build configuration
├── 📄 backend.spec               # PyInstaller spec
├── 📄 installer.nsh              # NSIS installer script
├── 📄 LICENSE.txt                # EULA for installer
│
├── 📁 assets/                    # Application icons
│   ├── icon.ico                  # Windows icon
│   └── icon.png                  # PNG icon
│
├── 📁 web/                       # React frontend (built)
│   └── (generated after build)
│
├── 📁 backend-dist/              # Python backend (compiled)
│   └── (generated after build)
│
├── 📁 dist/                      # Final installer output
│   └── Insapi-Marketing-Workspace-Setup-1.0.0.exe
│
└── 📚 Documentation/
    ├── BUILD_GUIDE.md            # Complete build instructions
    ├── INSTALLATION_GUIDE.md     # End-user guide
    ├── INSTALLER_FLOW.md         # Visual flow diagrams
    ├── QUICK_BUILD_REFERENCE.md  # Quick commands
    └── README.md                 # This file
```

---

## 🚀 Quick Start

### Prerequisites

Install these once on your Windows machine:

1. **Node.js 20 LTS** - https://nodejs.org/
2. **Yarn** - `npm install -g yarn`
3. **Python 3.11+** - https://www.python.org/downloads/

### Build the Installer

```powershell
# One command to build everything
yarn dist
```

**Output**: `dist/Insapi-Marketing-Workspace-Setup-1.0.0.exe`

---

## 📖 Documentation

| Document | Purpose |
|----------|---------|
| **BUILD_GUIDE.md** | Complete build instructions, troubleshooting, customization |
| **INSTALLATION_GUIDE.md** | End-user installation guide (distribute with installer) |
| **INSTALLER_FLOW.md** | Visual diagrams of installation process |
| **QUICK_BUILD_REFERENCE.md** | Quick command reference for developers |

---

## 🎨 Installer Features

### User Experience

1. **Welcome Screen**
   - Professional branding
   - Clear instructions

2. **License Agreement**
   - EULA display
   - Accept/decline option

3. **Installation Location**
   - Default location provided
   - User can customize
   - Space requirements shown

4. **Progress Display**
   - Real-time progress bar (0-100%)
   - Current file being installed
   - Status messages
   - **No terminal windows!**

5. **Completion**
   - Success confirmation
   - Option to launch immediately
   - Shortcuts created automatically

### Technical Features

- ✅ **Silent Backend** - No console windows
- ✅ **NSIS Installer** - Industry standard
- ✅ **LZMA Compression** - Smaller file size
- ✅ **Per-User Install** - No admin required
- ✅ **Registry Integration** - Proper Windows registration
- ✅ **Clean Uninstall** - Complete removal

---

## 🔧 Build Process

### Step-by-Step

```powershell
# 1. Build React frontend
cd ../frontend
yarn install
yarn build
xcopy /E /I build ..\desktop\web

# 2. Build Python backend
cd ../backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install pyinstaller

# 3. Compile backend to .exe
cd ../desktop
pyinstaller backend.spec --clean
xcopy /E /I dist\insapi-marketing-backend backend-dist

# 4. Build Windows installer
yarn install
yarn build:win
```

### Quick Rebuild

After code changes:

```powershell
# Frontend only
cd ../frontend && yarn build && xcopy /E /I build ..\desktop\web && cd ../desktop && yarn build:win

# Backend only
pyinstaller backend.spec --clean && xcopy /E /I dist\insapi-marketing-backend backend-dist && yarn build:win
```

---

## 📦 What Gets Built

### Installer Package

**File**: `Insapi-Marketing-Workspace-Setup-1.0.0.exe`  
**Size**: ~150-200 MB (self-contained)  
**Type**: Windows Installer (NSIS)

### Contents

The installer includes:
- ✅ Electron application shell
- ✅ React frontend (pre-built)
- ✅ Python backend (compiled to .exe)
- ✅ SQLite database engine
- ✅ All dependencies bundled
- ✅ Application icons
- ✅ Fonts and assets

**No additional software needed** - completely self-contained!

---

## 🎯 Installation Creates

### Shortcuts

**Desktop**:
```
Insapi Marketing Workspace.lnk
```

**Start Menu**:
```
Insapi Marketing/
├── Insapi Marketing Workspace.lnk
└── Uninstall.lnk
```

### Registry Entries

```
HKCU\Software\InsapiMarketing\Workspace
HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\{GUID}
```

### Data Storage

User data stored in:
```
%APPDATA%\insapi-marketing-workspace-desktop\data\
└── insapi_marketing_workspace.sqlite3
```

---

## ✅ Testing Checklist

Before distributing:

- [ ] Build completes without errors
- [ ] Installer runs on clean Windows machine
- [ ] No terminal windows appear
- [ ] Progress bar displays correctly
- [ ] Desktop shortcut created
- [ ] Start Menu entry created
- [ ] Application launches successfully
- [ ] Backend runs silently
- [ ] All features work (invoices, PDF, etc.)
- [ ] Uninstaller removes everything cleanly
- [ ] Can reinstall after uninstall

---

## 🐛 Troubleshooting

### Build Errors

**"electron-builder not found"**
```powershell
yarn install
```

**"pyinstaller not found"**
```powershell
cd ../backend
.venv\Scripts\activate
pip install pyinstaller
```

**"Cannot find backend-dist"**
```powershell
pyinstaller backend.spec --clean
xcopy /E /I dist\insapi-marketing-backend backend-dist
```

### Installer Issues

**Terminal windows appear**
- Check `backend.spec` has `console=False`
- Check `main.js` has `windowsHide: true`

**Shortcuts not created**
- Verify `installer.nsh` exists
- Check `package.json` NSIS config

**App won't start**
- Check backend executable exists in `backend-dist/`
- Verify `main.js` backend path is correct

---

## 🔄 Customization

### Change Version

Edit `package.json`:
```json
{
  "version": "1.0.0"  // Update this
}
```

### Change App Icon

Replace `assets/icon.ico` with your icon:
- Format: .ico file
- Sizes: 16x16, 32x32, 48x48, 256x256

### Modify License

Edit `LICENSE.txt` with your terms.

### Customize Installer

Edit `installer.nsh` for:
- Welcome message
- Branding text
- Custom actions
- Registry entries

---

## 📊 Specifications

| Feature | Value |
|---------|-------|
| **Installer Type** | NSIS |
| **Compression** | LZMA |
| **File Size** | ~150-200 MB |
| **Install Time** | 1-2 minutes |
| **Admin Required** | No (per-user) |
| **Console Windows** | None |
| **Progress Display** | Yes (0-100%) |
| **Shortcuts** | Desktop + Start Menu |
| **Uninstaller** | Included |
| **Windows Version** | 10/11 (64-bit) |

---

## 🚢 Distribution

### File to Distribute

```
dist/Insapi-Marketing-Workspace-Setup-1.0.0.exe
```

### Distribution Methods

1. **Direct Download** - Upload to website
2. **Email** - Send download link
3. **USB Drive** - Copy installer
4. **Cloud Storage** - Google Drive, Dropbox
5. **GitHub Releases** - Automated builds

### Include with Installer

- ✅ `INSTALLATION_GUIDE.md` (for users)
- ✅ Release notes
- ✅ System requirements
- ✅ Support contact info

---

## 🎓 Learning Resources

### For Developers

- **Electron Documentation**: https://www.electronjs.org/docs
- **Electron Builder**: https://www.electron.build/
- **NSIS Documentation**: https://nsis.sourceforge.io/Docs/
- **PyInstaller Guide**: https://pyinstaller.org/

### Project Documentation

- Read `BUILD_GUIDE.md` for detailed instructions
- Check `INSTALLER_FLOW.md` for visual diagrams
- See `QUICK_BUILD_REFERENCE.md` for commands

---

## 🔐 Security Notes

### Code Signing (Optional)

For production distribution, consider:
- **Code signing certificate** - Removes security warnings
- **EV Certificate** - Instant SmartScreen reputation
- **Cost**: ~$200-500/year

Without signing:
- Users see "Unknown publisher" warning
- Must click "More info" → "Run anyway"
- Normal for new software

### Antivirus

- Some antivirus may flag the installer (false positive)
- This is common for PyInstaller executables
- Submit to antivirus vendors for whitelisting
- Or get code signing certificate

---

## 📈 Future Enhancements

Potential improvements:

- [ ] Auto-update functionality
- [ ] Code signing certificate
- [ ] Multi-language support
- [ ] Custom installer themes
- [ ] Installer analytics
- [ ] Silent install mode
- [ ] MSI installer option

---

## 🆘 Support

### Getting Help

**Build Issues**:
1. Check `BUILD_GUIDE.md`
2. Review error messages
3. Check prerequisites installed
4. Try clean build

**Installer Issues**:
1. Check `INSTALLATION_GUIDE.md`
2. Test on clean Windows VM
3. Review Windows Event Viewer
4. Check antivirus logs

**Contact**:
- Email: support@insapimarketing.com
- Website: https://insapimarketing.com/support

---

## 📝 Version History

### v1.0.0 (May 25, 2026)
- ✅ Initial professional installer
- ✅ Silent backend execution
- ✅ Modern UI with progress bars
- ✅ Automatic shortcut creation
- ✅ Windows integration
- ✅ Clean uninstaller

---

## 🎉 Summary

This desktop folder contains a **production-ready, professional installer** that:

✅ Provides excellent user experience  
✅ Runs completely silently (no terminals)  
✅ Creates shortcuts automatically  
✅ Shows clear installation progress  
✅ Integrates properly with Windows  
✅ Is ready for commercial distribution  

**The installer is at the same quality level as professional commercial software!**

---

## 📞 Quick Links

- **Build Guide**: [BUILD_GUIDE.md](BUILD_GUIDE.md)
- **User Guide**: [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)
- **Flow Diagrams**: [INSTALLER_FLOW.md](INSTALLER_FLOW.md)
- **Quick Reference**: [QUICK_BUILD_REFERENCE.md](QUICK_BUILD_REFERENCE.md)

---

**Desktop Package Version**: 1.0.0  
**Last Updated**: May 25, 2026  
**Status**: ✅ Production Ready  
**Quality**: Professional / Commercial Grade

---

© 2026 Insapi Marketing. All rights reserved.
