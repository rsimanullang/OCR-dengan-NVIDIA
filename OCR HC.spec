# -*- mode: python ; coding: utf-8 -*-

import os
from PyInstaller.utils.hooks import collect_all

cv2_datas, cv2_binaries, cv2_hiddenimports = collect_all("cv2")

bundled_datas = list(cv2_datas)
bundled_binaries = list(cv2_binaries)
bundled_hiddenimports = list(cv2_hiddenimports)

for package in ("easyocr", "torch", "torchvision"):
    package_datas, package_binaries, package_hiddenimports = collect_all(package)
    bundled_datas.extend(package_datas)
    bundled_binaries.extend(package_binaries)
    bundled_hiddenimports.extend(package_hiddenimports)

bundled_hiddenimports = list(
    dict.fromkeys(
        bundled_hiddenimports
        + [
            "cv2",
            "numpy",
            "easyocr",
            "torch",
            "torchvision",
            "PIL",
            "PIL.Image",
            "rarfile",
            "tkinter",
            "tkinter.filedialog",
            "tkinter.ttk",
        ]
    )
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
