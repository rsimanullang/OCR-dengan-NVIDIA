# Cek Attachment OWS (`OCR HC`)

Parallel in-memory OCR processor menggunakan **EasyOCR** (PyTorch, mendukung GPU CUDA NVIDIA) untuk mengekstrak data **G-NetTrack** dan **Speedtest** dari arsip `.rar` / `.zip` (berisi gambar maupun video) dan menyimpannya ke file CSV (`ocr_result.csv`).

## Fitur Utama

- Memproses arsip `.rar` dan `.zip` secara paralel (`1–10` worker, default otomatis menyesuaikan jumlah CPU hingga 10 worker).
- Mendukung gambar (`.jpg`, `.jpeg`, `.png`, `.bmp`, `.webp`, `.tif`, `.tiff`) dan video (`.mp4`, `.avi`, `.mov`, `.mkv`, `.3gp`, `.webm`).
- Mengekstrak parameter G-NetTrack (`Longitude`, `Latitude`, `MCC`, `MNC`, `Serving Type`, `eNodeBID`, `PCI`, `CID`, `RSRP`, `SINR`) serta skor/validasi.
- Mengklasifikasikan dan mem-parsing hasil Speedtest (`Download` / `Upload` dalam Mbps).
- Menghasilkan output `ocr_result.csv` langsung di dalam folder arsip yang dipilih.
- Tersedia antarmuka GUI (Tkinter) untuk memilih jumlah worker, perangkat pemrosesan (CPU atau GPU NVIDIA), dan folder target, serta opsi CLI (`--folder`, `--workers`, `--device`, `--no-pause`).

## Struktur File

- `OCR HC.py` — Script utama aplikasi OCR.
- `Start OCR HC.bat` — Launcher Windows (menjalankan `OCR HC.exe` jika tersedia, atau mengecek Python, menginstal dependensi, lalu menjalankan `OCR HC.py`).
- `OCR HC.spec` — Konfigurasi build PyInstaller untuk mempaketkan `OCR HC.exe` beserta EasyOCR/PyTorch dan `UnRAR.exe`.
- `requirements.txt` — Daftar dependensi Python.

## Prasyarat

1. **Python 3** (jika menjalankan langsung dari `OCR HC.py` atau `Start OCR HC.bat`).
2. Dependensi EasyOCR dan PyTorch CUDA 12.4 dari `requirements.txt`.
3. NVIDIA GPU dengan driver yang sesuai untuk memakai CUDA; mode `auto` memakai CUDA jika tes kernel berhasil dan beralih ke CPU bila tidak.
4. **7-Zip** atau **WinRAR (`UnRAR.exe`)** untuk mengekstrak arsip `.rar`.

## Cara Menjalankan

### Menggunakan Launcher Windows
Jalankan `Start OCR HC.bat` (klik dua kali atau melalui Command Prompt), lalu pilih `1` untuk Processor (CPU) atau `2` untuk GPU NVIDIA (CUDA). GPU memerlukan PyTorch CUDA yang mendukung kartu NVIDIA tersebut.

### Melalui Terminal / CLI
```bash
pip install -r requirements.txt
python "OCR HC.py"
```

Atau dengan argumen CLI langsung tanpa popup GUI:
```bash
python "OCR HC.py" --folder "D:\Path\Ke\Folder\Arsip" --workers 4 --no-pause
```

Dialog pembuka menyediakan pilihan **Processor (CPU)** atau **NVIDIA GPU (CUDA)**. Jika CUDA dipilih, OCR menggunakan batch pengenalan 16 dan hingga 4 archive worker agar ekstraksi/preprocessing dapat berjalan sambil GPU mengenali teks. Dialog `OCR_MAX_WORKERS` dilewati; jumlah worker dapat ditentukan manual dengan `--workers`. Di CLI, gunakan `--device cpu` atau `--device cuda`; `--device cuda` akan menampilkan error bila CUDA tidak tersedia atau GPU tidak didukung build PyTorch yang dipasang. Mode `--device auto` memilih CUDA bila tes kernel berhasil dan CPU jika tidak. Bobot model EasyOCR diunduh pada pemakaian pertama.

## Build Executable (Opsional)

Untuk membuat executable standalone menggunakan PyInstaller:
```bash
pip install pyinstaller
pyinstaller "OCR HC.spec"
```
