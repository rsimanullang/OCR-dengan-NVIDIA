@echo off
setlocal
chcp 65001 >nul

cd /d "%~dp0"

set "APP_EXE="
if exist "%~dp0OCR HC.exe" set "APP_EXE=%~dp0OCR HC.exe"
if not defined APP_EXE if exist "%~dp0dist\OCR HC.exe" set "APP_EXE=%~dp0dist\OCR HC.exe"

if exist "%~dp0.venv\Scripts\python.exe" (
    set "PYTHON_CMD="%~dp0.venv\Scripts\python.exe""
    goto :check_python
)

where py >nul 2>&1
if %errorlevel%==0 (
    py -3.13 --version >nul 2>&1
    if not errorlevel 1 (
        set "PYTHON_CMD=py -3.13"
        goto :check_python
    )
    py -3.12 --version >nul 2>&1
    if not errorlevel 1 (
        set "PYTHON_CMD=py -3.12"
        goto :check_python
    )
    py -3.11 --version >nul 2>&1
    if not errorlevel 1 (
        set "PYTHON_CMD=py -3.11"
        goto :check_python
    )
)

where python >nul 2>&1
if %errorlevel%==0 (
    set "PYTHON_CMD=python"
    goto :check_python
)

if defined APP_EXE goto :choose_device

echo Python tidak ditemukan.
echo Install Python 3.11-3.13, atau sediakan OCR HC.exe.
pause
goto :end

:check_python
%PYTHON_CMD% -c "import numpy, cv2, easyocr, torch, rarfile" >nul 2>&1
if errorlevel 1 (
    echo Dependensi OCR belum lengkap. Menginstal paket yang diperlukan...
    %PYTHON_CMD% -m pip install -r requirements.txt
    if errorlevel 1 goto :install_failed
)

:choose_device
echo.
echo Pilih perangkat OCR:
echo   1. Processor (CPU)
echo   2. GPU NVIDIA (CUDA)
choice /c 12 /n /m "Pilihan [1/2]: "
if errorlevel 2 (
    set "OCR_DEVICE=cuda"
) else (
    set "OCR_DEVICE=cpu"
)

if defined PYTHON_CMD (
    %PYTHON_CMD% "OCR HC.py" --device %OCR_DEVICE%
) else (
    start "" /wait "%APP_EXE%" --device %OCR_DEVICE%
)
if errorlevel 1 pause
goto :end

:install_failed
echo Gagal menginstal dependensi Python.
echo Gunakan Python 3.11-3.13 dan periksa koneksi internet.
pause

:end
endlocal
