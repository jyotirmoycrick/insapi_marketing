# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec to bundle FastAPI backend into a single Windows .exe
# This creates a COMPLETELY STANDALONE executable that works on ANY Windows machine
# NO Python installation required on target machine

import os
import sys
from PyInstaller.utils.hooks import collect_submodules, collect_data_files, collect_all

block_cipher = None

# Collect ALL data files
datas = []
datas += [("../backend/assets", "assets")]
datas += [("../backend/.env.production", ".env")]

# Collect ALL hidden imports to ensure everything works
hiddenimports = []

# Collect EVERYTHING from these packages
for pkg in ["uvicorn", "fastapi", "starlette", "pydantic", "pydantic_core", 
            "numpy", "pandas", "openpyxl", "reportlab", "qrcode", "PIL"]:
    try:
        hiddenimports += collect_submodules(pkg)
    except:
        pass

# CRITICAL: Include ALL encodings - this fixes the "Failed to import encodings module" error
hiddenimports += collect_submodules("encodings")
hiddenimports += [
    # ALL encoding modules
    "encodings",
    "encodings.aliases",
    "encodings.ascii",
    "encodings.base64_codec",
    "encodings.big5",
    "encodings.big5hkscs",
    "encodings.bz2_codec",
    "encodings.charmap",
    "encodings.cp037",
    "encodings.cp1006",
    "encodings.cp1026",
    "encodings.cp1125",
    "encodings.cp1140",
    "encodings.cp1250",
    "encodings.cp1251",
    "encodings.cp1252",
    "encodings.cp1253",
    "encodings.cp1254",
    "encodings.cp1255",
    "encodings.cp1256",
    "encodings.cp1257",
    "encodings.cp1258",
    "encodings.cp273",
    "encodings.cp424",
    "encodings.cp437",
    "encodings.cp500",
    "encodings.cp720",
    "encodings.cp737",
    "encodings.cp775",
    "encodings.cp850",
    "encodings.cp852",
    "encodings.cp855",
    "encodings.cp856",
    "encodings.cp857",
    "encodings.cp858",
    "encodings.cp860",
    "encodings.cp861",
    "encodings.cp862",
    "encodings.cp863",
    "encodings.cp864",
    "encodings.cp865",
    "encodings.cp866",
    "encodings.cp869",
    "encodings.cp874",
    "encodings.cp875",
    "encodings.cp932",
    "encodings.cp949",
    "encodings.cp950",
    "encodings.euc_jis_2004",
    "encodings.euc_jisx0213",
    "encodings.euc_jp",
    "encodings.euc_kr",
    "encodings.gb18030",
    "encodings.gb2312",
    "encodings.gbk",
    "encodings.hex_codec",
    "encodings.hp_roman8",
    "encodings.hz",
    "encodings.idna",
    "encodings.iso2022_jp",
    "encodings.iso2022_jp_1",
    "encodings.iso2022_jp_2",
    "encodings.iso2022_jp_2004",
    "encodings.iso2022_jp_3",
    "encodings.iso2022_jp_ext",
    "encodings.iso2022_kr",
    "encodings.iso8859_1",
    "encodings.iso8859_10",
    "encodings.iso8859_11",
    "encodings.iso8859_13",
    "encodings.iso8859_14",
    "encodings.iso8859_15",
    "encodings.iso8859_16",
    "encodings.iso8859_2",
    "encodings.iso8859_3",
    "encodings.iso8859_4",
    "encodings.iso8859_5",
    "encodings.iso8859_6",
    "encodings.iso8859_7",
    "encodings.iso8859_8",
    "encodings.iso8859_9",
    "encodings.johab",
    "encodings.koi8_r",
    "encodings.koi8_t",
    "encodings.koi8_u",
    "encodings.kz1048",
    "encodings.latin_1",
    "encodings.mac_arabic",
    "encodings.mac_centeuro",
    "encodings.mac_croatian",
    "encodings.mac_cyrillic",
    "encodings.mac_farsi",
    "encodings.mac_greek",
    "encodings.mac_iceland",
    "encodings.mac_latin2",
    "encodings.mac_roman",
    "encodings.mac_romanian",
    "encodings.mac_turkish",
    "encodings.mbcs",
    "encodings.oem",
    "encodings.palmos",
    "encodings.ptcp154",
    "encodings.punycode",
    "encodings.quopri_codec",
    "encodings.raw_unicode_escape",
    "encodings.rot_13",
    "encodings.shift_jis",
    "encodings.shift_jis_2004",
    "encodings.shift_jisx0213",
    "encodings.tis_620",
    "encodings.undefined",
    "encodings.unicode_escape",
    "encodings.utf_16",
    "encodings.utf_16_be",
    "encodings.utf_16_le",
    "encodings.utf_32",
    "encodings.utf_32_be",
    "encodings.utf_32_le",
    "encodings.utf_7",
    "encodings.utf_8",
    "encodings.utf_8_sig",
    "encodings.uu_codec",
    "encodings.zlib_codec",
    
    # Core Python modules
    "sqlite3",
    "json",
    "csv",
    "datetime",
    "decimal",
    "uuid",
    "hashlib",
    "hmac",
    "base64",
    "urllib",
    "urllib3",
    "certifi",
    "ssl",
    
    # Application dependencies
    "dotenv",
    "python_dotenv",
]

a = Analysis(
    ["entry.py"],
    pathex=["../backend"],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    runtime_hooks=[],
    excludes=["tkinter", "matplotlib", "scipy"],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="insapi-marketing-backend",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Electron launches this hidden with windowsHide to avoid a visible console
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon="assets/icon.ico",
)
