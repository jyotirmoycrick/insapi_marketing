# Installation Guide
## Insapi Marketing Workspace

Welcome! This guide will help you install Insapi Marketing Workspace on your Windows computer.

---

## 📥 Download

Download the installer:
- **File**: `Insapi-Marketing-Workspace-Setup-1.0.0.exe`
- **Size**: ~150-200 MB
- **Requirements**: Windows 10 or Windows 11 (64-bit)

---

## 🚀 Installation Steps

### Step 1: Run the Installer

1. **Double-click** the downloaded `.exe` file
2. If Windows shows a security warning:
   - Click **"More info"**
   - Click **"Run anyway"**
   
   *(This is normal for new software not yet widely distributed)*

### Step 2: Welcome Screen

1. Read the welcome message
2. Click **"Next"** to continue

### Step 3: License Agreement

1. Read the End User License Agreement (EULA)
2. Select **"I accept the agreement"**
3. Click **"Next"**

### Step 4: Choose Installation Location

**Default location** (recommended):
```
C:\Users\[YourName]\AppData\Local\Programs\insapi-marketing-workspace-desktop
```

**To change location**:
1. Click **"Browse..."**
2. Select your preferred folder
3. Click **"Next"**

💡 **Tip**: The default location doesn't require administrator rights!

### Step 5: Installation Progress

The installer will now:
- ✅ Extract files
- ✅ Install the application
- ✅ Create shortcuts
- ✅ Register in Windows

**You'll see**:
- Progress bar (0-100%)
- Current file being installed
- Status messages

⏱️ **Time**: Usually takes 1-2 minutes

**No terminal windows will appear** - everything runs silently in the background!

### Step 6: Completion

1. Installation complete! ✅
2. **Optional**: Check "Launch Insapi Marketing Workspace"
3. Click **"Finish"**

---

## 🎯 What Gets Installed

### Shortcuts Created

**Desktop**:
- `Insapi Marketing Workspace` - Double-click to launch

**Start Menu**:
- `Insapi Marketing` folder containing:
  - `Insapi Marketing Workspace` - Launch the app
  - `Uninstall` - Remove the software

### Files Installed

All files are installed in the location you chose (default: AppData\Local\Programs)

**Includes**:
- Application executable
- Backend server (runs automatically)
- Database engine (SQLite)
- All required libraries
- Icons and assets

**Total size**: ~200-250 MB

---

## 🎮 First Launch

### Starting the Application

**Method 1**: Desktop shortcut
- Double-click the desktop icon

**Method 2**: Start Menu
- Click Start → Insapi Marketing → Insapi Marketing Workspace

**Method 3**: Search
- Press Windows key
- Type "Insapi Marketing"
- Click the app

### What Happens on First Launch

1. **Backend starts** (silently in background)
   - No terminal windows appear
   - Takes 3-5 seconds to initialize

2. **Application window opens**
   - Shows the Dashboard
   - Ready to use immediately

3. **Database created**
   - Stored in: `%APPDATA%\insapi-marketing-workspace-desktop\data\`
   - Your data is saved locally on your computer

### Initial Setup

On first launch, you'll want to:

1. **Go to Settings** (sidebar)
2. **Fill in your organization details**:
   - Company name
   - Owner name
   - Email, phone
   - Address
   - Bank details
   - UPI ID (for invoice QR codes)

3. **Set your targets**:
   - Daily revenue target
   - Monthly revenue target

4. **Customize invoice settings**:
   - Invoice prefix (default: IM)
   - Default notes
   - WhatsApp template

---

## ✅ Verify Installation

### Check if Installed Correctly

1. **Open Windows Settings**
   - Press `Win + I`
   - Go to **Apps** → **Installed apps**
   - Search for "Insapi Marketing Workspace"
   - Should appear in the list

2. **Check Shortcuts**
   - Desktop icon exists
   - Start Menu entry exists

3. **Launch the App**
   - Should open without errors
   - Dashboard should load

---

## 🔧 Troubleshooting

### Installer Won't Run

**Problem**: "Windows protected your PC" message

**Solution**:
1. Click "More info"
2. Click "Run anyway"
3. This is normal for new software

---

**Problem**: "This app can't run on your PC"

**Solution**:
- You need Windows 10 or 11 (64-bit)
- Check your Windows version: `Win + Pause/Break`

---

### Installation Fails

**Problem**: "Installation failed" or error message

**Solution**:
1. Close all programs
2. Restart your computer
3. Run installer again
4. Try installing to a different location

---

**Problem**: Not enough disk space

**Solution**:
- Free up at least 500 MB of space
- Or install to a different drive (e.g., D:\)

---

### Application Won't Start

**Problem**: Nothing happens when clicking shortcut

**Solution**:
1. Wait 10 seconds (backend is starting)
2. Check Task Manager (`Ctrl + Shift + Esc`)
   - Look for "Insapi Marketing Workspace"
3. If not there, try launching again

---

**Problem**: "Backend failed to start" error

**Solution**:
1. Restart your computer
2. Check if antivirus is blocking the app
3. Add exception for the installation folder
4. Try reinstalling

---

**Problem**: White screen or blank window

**Solution**:
1. Wait 10-15 seconds (loading)
2. Press `Ctrl + R` to reload
3. Close and reopen the app
4. Check internet connection (not required, but helps)

---

### Antivirus Warnings

**Problem**: Antivirus flags the installer

**Solution**:
- This is a "false positive" (common for new software)
- The software is safe and doesn't contain viruses
- Add exception in your antivirus settings
- Or temporarily disable antivirus during installation

---

## 🗑️ Uninstallation

### How to Uninstall

**Method 1**: Windows Settings
1. Press `Win + I`
2. Go to **Apps** → **Installed apps**
3. Find "Insapi Marketing Workspace"
4. Click **three dots** → **Uninstall**
5. Confirm

**Method 2**: Start Menu
1. Click Start
2. Go to **Insapi Marketing** folder
3. Click **Uninstall**
4. Follow prompts

**Method 3**: Control Panel
1. Open Control Panel
2. Programs → Uninstall a program
3. Find "Insapi Marketing Workspace"
4. Click **Uninstall**

### What Gets Removed

✅ Application files  
✅ Desktop shortcut  
✅ Start Menu entries  
✅ Registry entries  

⚠️ **Your data is preserved** (invoices, clients, etc.)
- Location: `%APPDATA%\insapi-marketing-workspace-desktop\data\`
- Delete manually if you want to remove data

---

## 💾 Data Location

Your business data is stored locally:

```
C:\Users\[YourName]\AppData\Roaming\insapi-marketing-workspace-desktop\data\
```

**Contains**:
- `insapi_marketing_workspace.sqlite3` - Your database
- All invoices, clients, projects, tasks, payments

**Backup**: Copy this folder to backup your data!

---

## 🔄 Updates

### How to Update

1. Download the new installer
2. Run it (will detect existing installation)
3. Choose "Update" or "Reinstall"
4. Your data is preserved automatically

**Note**: Always backup your data before updating!

---

## 📞 Support

### Need Help?

**Email**: support@insapimarketing.com  
**Website**: https://insapimarketing.com/support

### Before Contacting Support

Please have ready:
- Windows version
- Installation location
- Error message (if any)
- Screenshot of the problem

---

## 🎓 Getting Started

After installation, check out:

1. **Dashboard** - Overview of your business
2. **Clients** - Add your clients
3. **Invoices** - Create your first invoice
4. **Settings** - Configure your details

**Tip**: Start by adding a client, then create an invoice!

---

## ✨ Features

What you can do with Insapi Marketing Workspace:

✅ Create professional invoices with UPI QR codes  
✅ Manage clients and projects  
✅ Track payments and revenue  
✅ Generate PDF invoices  
✅ Send invoices via WhatsApp  
✅ Maintain credit ledger (khata)  
✅ View analytics and insights  
✅ Manage tasks with Kanban board  
✅ Set and track revenue targets  

**All data stays on your computer** - no internet required!

---

## 🔒 Privacy & Security

- ✅ All data stored locally on your computer
- ✅ No data sent to external servers
- ✅ No account or login required
- ✅ No tracking or analytics
- ✅ Your data is yours

**Recommendation**: Backup your data folder regularly!

---

**Installation Guide Version**: 1.0  
**Last Updated**: May 25, 2026  
**Software Version**: 1.0.0
