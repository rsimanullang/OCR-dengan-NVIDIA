@echo off
setlocal
chcp 65001 >nul

cd /d "%~dp0"

if exist "%~dp0OCR HC.exe" (
    start "" /wait "%~dp0OCR HC.exe"
    goto :end
)

if exist "%~dp0dist\OCR HC.exe" (
    start "" /wait "%~dp0dist\OCR HC.exe"
    goto :end
)

where py >nul 2>&1
if %errorlevel%==0 (
    set "PYTHON=py -3"
    goto :check_python
)

where python >nul 2>&1
if %errorlevel%==0 (
    set "PYTHON=python"
    goto :check_python
)

echo Python tidak ditemukan.
echo Install Python 3 atau gunakan OCR HC.exe.
pause
goto :end

:check_python
%PYTHON% -c "import numpy, cv2, pytesseract, rarfile" >nul 2>&1
if errorlevel 1 (
    echo Dependensi OCR belum lengkap. Menginstal paket yang diperlukan...
    %PYTHON% -m pip install numpy opencv-python pytesseract rarfile
    if errorlevel 1 goto :install_failed
)

%PYTHON% "OCR HC.py"
if errorlevel 1 pause
goto :end

:install_failed
echo Gagal menginstal dependensi Python.
echo Periksa koneksi internet dan pastikan pip tersedia untuk Python 3.
pause

:end
endlocal
