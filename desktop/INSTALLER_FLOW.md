# Installer Flow Diagram
## Insapi Marketing Workspace

---

## 🎬 Installation Process Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    USER DOWNLOADS INSTALLER                  │
│         Insapi-Marketing-Workspace-Setup-1.0.0.exe          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    USER RUNS INSTALLER                       │
│                  (Double-click .exe file)                    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   WINDOWS SECURITY CHECK                     │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Windows protected your PC                            │  │
│  │  [More info] → [Run anyway]                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      WELCOME SCREEN                          │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  [Logo] Insapi Marketing Workspace                    │  │
│  │                                                        │  │
│  │  Welcome to Setup Wizard                              │  │
│  │  This will install the application                    │  │
│  │                                                        │  │
│  │                            [Cancel] [Next >]          │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   LICENSE AGREEMENT                          │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  END USER LICENSE AGREEMENT                           │  │
│  │  ┌─────────────────────────────────────────────────┐  │  │
│  │  │ Copyright © 2026 Insapi Marketing               │  │  │
│  │  │ ... (scrollable EULA text) ...                  │  │  │
│  │  └─────────────────────────────────────────────────┘  │  │
│  │                                                        │  │
│  │  ○ I do not accept the agreement                      │  │
│  │  ● I accept the agreement                             │  │
│  │                                                        │  │
│  │                            [< Back] [Next >]          │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                 CHOOSE INSTALL LOCATION                      │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Select Destination Location                          │  │
│  │                                                        │  │
│  │  ┌──────────────────────────────────────────────┐    │  │
│  │  │ C:\Users\...\AppData\Local\Programs\...     │    │  │
│  │  └──────────────────────────────────────────────┘    │  │
│  │                                      [Browse...]      │  │
│  │                                                        │  │
│  │  Space required: 250 MB                               │  │
│  │  Space available: 50 GB                               │  │
│  │                                                        │  │
│  │                            [< Back] [Install]         │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    INSTALLATION PROGRESS                     │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Installing Insapi Marketing Workspace                │  │
│  │                                                        │  │
│  │  ████████████████░░░░░░░░░░░░░░░░░░░░░░  45%        │  │
│  │                                                        │  │
│  │  Status: Extracting files...                          │  │
│  │  Current: backend-dist/insapi-marketing-backend.exe   │  │
│  │                                                        │  │
│  │  ✓ Extracting application files                       │  │
│  │  ✓ Installing dependencies                            │  │
│  │  → Creating shortcuts...                              │  │
│  │    Registering application...                         │  │
│  │                                                        │  │
│  │                                      [Cancel]         │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  NO TERMINAL WINDOWS - ALL SILENT!                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    CREATING SHORTCUTS                        │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  ✓ Desktop shortcut created                           │  │
│  │  ✓ Start Menu entry created                           │  │
│  │  ✓ Uninstaller registered                             │  │
│  │  ✓ Windows registry updated                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   INSTALLATION COMPLETE                      │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Completing Insapi Marketing Workspace Setup          │  │
│  │                                                        │  │
│  │  ✓ Installation completed successfully!               │  │
│  │                                                        │  │
│  │  Shortcuts created:                                    │  │
│  │  • Desktop: Insapi Marketing Workspace                │  │
│  │  • Start Menu: Insapi Marketing folder                │  │
│  │                                                        │  │
│  │  ☑ Launch Insapi Marketing Workspace                  │  │
│  │                                                        │  │
│  │                                      [Finish]         │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────┴─────────┐
                    │                   │
                    ▼                   ▼
         ┌──────────────────┐  ┌──────────────────┐
         │  User clicks     │  │  User clicks     │
         │  [Finish]        │  │  [Finish] with   │
         │                  │  │  ☑ Launch        │
         └──────────────────┘  └──────────────────┘
                    │                   │
                    ▼                   ▼
         ┌──────────────────┐  ┌──────────────────┐
         │  Installer       │  │  App launches    │
         │  closes          │  │  automatically   │
         └──────────────────┘  └──────────────────┘
                                        │
                                        ▼
                              ┌──────────────────┐
                              │  Backend starts  │
                              │  (SILENTLY)      │
                              │  No console!     │
                              └──────────────────┘
                                        │
                                        ▼
                              ┌──────────────────┐
                              │  App window      │
                              │  opens           │
                              │  Dashboard ready │
                              └──────────────────┘
```

---

## 🎯 What Gets Installed

```
Installation Directory
└── insapi-marketing-workspace-desktop/
    ├── Insapi Marketing Workspace.exe  ← Main application
    ├── main.js                         ← Electron main process
    ├── preload.js                      ← Electron preload
    ├── package.json                    ← App metadata
    ├── assets/
    │   └── icon.ico                    ← Application icon
    ├── web/                            ← React frontend (built)
    │   ├── index.html
    │   ├── static/
    │   │   ├── css/
    │   │   └── js/
    │   └── ...
    └── resources/
        └── backend/
            └── insapi-marketing-backend.exe  ← Python backend (compiled)
```

---

## 📍 Shortcuts Created

```
Desktop
└── Insapi Marketing Workspace.lnk
    → Points to: [Install Dir]\Insapi Marketing Workspace.exe

Start Menu
└── Insapi Marketing\
    ├── Insapi Marketing Workspace.lnk
    │   → Points to: [Install Dir]\Insapi Marketing Workspace.exe
    └── Uninstall.lnk
        → Points to: [Install Dir]\Uninstall.exe
```

---

## 🗂️ Registry Entries

```
HKEY_CURRENT_USER\Software\InsapiMarketing\Workspace
├── InstallPath = "C:\Users\...\Programs\insapi-marketing-workspace-desktop"
└── Version = "1.0.0"

HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Uninstall\{GUID}
├── DisplayName = "Insapi Marketing Workspace"
├── DisplayIcon = "[Install Dir]\Insapi Marketing Workspace.exe"
├── Publisher = "Insapi Marketing"
├── DisplayVersion = "1.0.0"
├── URLInfoAbout = "https://insapimarketing.com"
├── HelpLink = "https://insapimarketing.com/support"
├── UninstallString = "[Install Dir]\Uninstall.exe"
├── NoModify = 1
└── NoRepair = 1
```

---

## 🚀 Application Launch Flow

```
User clicks shortcut
        │
        ▼
┌────────────────────┐
│ Electron starts    │
│ (main.js)          │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Check for backend  │
│ executable         │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Start backend      │
│ SILENTLY           │
│ (no console)       │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Wait for backend   │
│ to be ready        │
│ (health check)     │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Create app window  │
│ Load React UI      │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Dashboard appears  │
│ Ready to use!      │
└────────────────────┘
```

---

## 🗑️ Uninstallation Flow

```
User initiates uninstall
        │
        ├─── From Windows Settings
        ├─── From Start Menu
        └─── From Control Panel
        │
        ▼
┌────────────────────┐
│ Uninstaller runs   │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Confirm dialog     │
│ "Are you sure?"    │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Stop running app   │
│ (if running)       │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Remove files       │
│ from install dir   │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Delete shortcuts   │
│ • Desktop          │
│ • Start Menu       │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Clean registry     │
│ entries            │
└────────────────────┘
        │
        ▼
┌────────────────────┐
│ Uninstall complete │
│ (Data preserved)   │
└────────────────────┘
```

**Note**: User data in `%APPDATA%` is preserved!

---

## 📊 Progress Bar Stages

```
0%   ████░░░░░░░░░░░░░░░░░░░░░░░░░░░░  Initializing...
15%  ████████░░░░░░░░░░░░░░░░░░░░░░░░  Extracting files...
45%  ████████████████░░░░░░░░░░░░░░░░  Installing application...
70%  ████████████████████████░░░░░░░░  Creating shortcuts...
85%  ███████████████████████████░░░░░  Registering application...
95%  ██████████████████████████████░░  Finalizing...
100% ████████████████████████████████  Complete!
```

---

## 🎨 Visual Elements

### Icons Used
- **Installer icon**: `assets/icon.ico`
- **Desktop shortcut**: Same icon
- **Start Menu**: Same icon
- **Uninstaller**: Same icon

### Branding
- **Company**: Insapi Marketing
- **Product**: Insapi Marketing Workspace
- **Colors**: Professional blue/white theme
- **Logo**: Displayed on welcome screen

---

## ⚙️ Technical Details

### Installer Technology
- **System**: NSIS (Nullsoft Scriptable Install System)
- **Compression**: LZMA (high compression ratio)
- **Size**: ~150-200 MB compressed
- **Unpacked**: ~250-300 MB

### Installation Type
- **Mode**: Per-user (no admin required)
- **Location**: User's AppData\Local\Programs
- **Elevation**: Optional (for system-wide install)

### Backend Execution
- **Method**: PyInstaller compiled .exe
- **Console**: Disabled (windowsHide: true)
- **Output**: Suppressed (stdio: "ignore")
- **Process**: Background service

---

**Diagram Version**: 1.0  
**Last Updated**: May 25, 2026  
**Status**: Production Ready
