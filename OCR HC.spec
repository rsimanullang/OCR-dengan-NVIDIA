# -*- mode: python ; coding: utf-8 -*-

import os
import pefile
from PyInstaller.utils.hooks import collect_all

cv2_datas, cv2_binaries, cv2_hiddenimports = collect_all("cv2")

bundled_datas = list(cv2_datas)
bundled_binaries = list(cv2_binaries)
bundled_hiddenimports = list(
    dict.fromkeys(
        cv2_hiddenimports
        + [
            "cv2",
            "numpy",
            "pytesseract",
            "pytesseract.pytesseract",
            "PIL",
            "PIL.Image",
            "rarfile",
            "tkinter",
            "tkinter.filedialog",
            "tkinter.ttk",
        ]
    )
)

tesseract_dir = r"C:\Program Files\Tesseract-OCR"
if os.path.isdir(tesseract_dir):
    seen = set()
    queue = ["tesseract.exe"]
    while queue:
        fname = queue.pop(0)
        fl = fname.lower()
        if fl in seen:
            continue
        seen.add(fl)
        fpath = os.path.join(tesseract_dir, fname)
        if not os.path.isfile(fpath):
            continue
        bundled_datas.append((fpath, "tesseract"))
        pe = pefile.PE(fpath, fast_load=True)
        pe.parse_data_directories(
            directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]]
        )
        if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
            for entry in pe.DIRECTORY_ENTRY_IMPORT:
                dll = entry.dll.decode()
                if os.path.isfile(os.path.join(tesseract_dir, dll)):
                    queue.append(dll)

    tessdata_dir = os.path.join(tesseract_dir, "tessdata")
    for fname in ("eng.traineddata", "osd.traineddata"):
        fpath = os.path.join(tessdata_dir, fname)
        if os.path.isfile(fpath):
            bundled_datas.append((fpath, os.path.join("tesseract", "tessdata")))
    for sub in ("configs", "tessconfigs"):
        sub_path = os.path.join(tessdata_dir, sub)
        if os.path.isdir(sub_path):
            bundled_datas.append(
                (sub_path, os.path.join("tesseract", "tessdata", sub))
            )

unrar_exe = r"C:\Program Files\WinRAR\UnRAR.exe"
if os.path.isfile(unrar_exe):
    bundled_datas.append((unrar_exe, "bin"))

a = Analysis(
    ["OCR HC.py"],
    pathex=[],
    binaries=bundled_binaries,
    datas=bundled_datas,
    hiddenimports=bundled_hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="OCR HC",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
