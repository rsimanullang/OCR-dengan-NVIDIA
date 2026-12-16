# Cek Attachment OWS (`OCR HC`)

Parallel in-memory OCR processor untuk mengekstrak data **G-NetTrack** dan **Speedtest** dari arsip `.rar` / `.zip` (berisi gambar maupun video) dan menyimpannya ke file CSV (`ocr_result.csv`).

## Fitur Utama

- Memproses arsip `.rar` dan `.zip` secara paralel (`1–10` worker, default otomatis menyesuaikan jumlah CPU hingga 10 worker).
- Mendukung gambar (`.jpg`, `.jpeg`, `.png`, `.bmp`, `.webp`, `.tif`, `.tiff`) dan video (`.mp4`, `.avi`, `.mov`, `.mkv`, `.3gp`, `.webm`).
- Mengekstrak parameter G-NetTrack (`Longitude`, `Latitude`, `MCC`, `MNC`, `Serving Type`, `eNodeBID`, `PCI`, `CID`, `RSRP`, `SINR`) serta skor/validasi.
- Mengklasifikasikan dan mem-parsing hasil Speedtest (`Download` / `Upload` dalam Mbps).
- Menghasilkan output `ocr_result.csv` langsung di dalam folder arsip yang dipilih.
- Tersedia antarmuka GUI (Tkinter) untuk memilih jumlah worker dan folder target, serta opsi CLI (`--folder`, `--workers`, `--no-pause`).

## Struktur File

- `OCR HC.py` — Script utama aplikasi OCR.
- `Start OCR HC.bat` — Launcher Windows (menjalankan `OCR HC.exe` jika tersedia, atau mengecek Python, menginstal dependensi, lalu menjalankan `OCR HC.py`).
- `OCR HC.spec` — Konfigurasi build PyInstaller untuk mempaketkan `OCR HC.exe` beserta `Tesseract-OCR` dan `UnRAR.exe`.
- `requirements.txt` — Daftar dependensi Python.

## Prasyarat

1. **Python 3** (jika menjalankan langsung dari `OCR HC.py` atau `Start OCR HC.bat`).
2. **Tesseract OCR** terpasang di Windows (default dicari di `C:\Program Files\Tesseract-OCR`).
3. **7-Zip** atau **WinRAR (`UnRAR.exe`)** untuk mengekstrak arsip `.rar`.

## Cara Menjalankan

### Menggunakan Launcher Windows
Jalankan `Start OCR HC.bat` (klik dua kali atau melalui Command Prompt).

### Melalui Terminal / CLI
```bash
pip install -r requirements.txt
python "OCR HC.py"
```

Atau dengan argumen CLI langsung tanpa popup GUI:
```bash
python "OCR HC.py" --folder "D:\Path\Ke\Folder\Arsip" --workers 4 --no-pause
```

## Build Executable (Opsional)

Untuk membuat executable standalone menggunakan PyInstaller:
```bash
pip install pyinstaller pefile
pyinstaller "OCR HC.spec"
```
