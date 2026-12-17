# Cek Attachment OWS (`OCR HC`) — v2.0.0

Parallel in-memory OCR processor menggunakan **EasyOCR** (PyTorch, mendukung GPU CUDA NVIDIA) untuk mengekstrak data **G-NetTrack** dan **Speedtest** dari arsip `.rar` / `.zip` (berisi gambar maupun video) dan menyimpannya ke file CSV (`ocr_result.csv`).

Versi 2.0.0 menambahkan mode GPU seimbang/maksimal dengan ukuran batch dan jumlah worker arsip yang berbeda.

## Fitur Utama

- Memproses arsip `.rar` dan `.zip` secara paralel (`1–10` worker, default otomatis menyesuaikan jumlah CPU hingga 10 worker).
- Mendukung gambar (`.jpg`, `.jpeg`, `.png`, `.bmp`, `.webp`, `.tif`, `.tiff`) dan video (`.mp4`, `.avi`, `.mov`, `.mkv`, `.3gp`, `.webm`).
- Mengekstrak parameter G-NetTrack (`Longitude`, `Latitude`, `MCC`, `MNC`, `Serving Type`, `eNodeBID`, `PCI`, `CID`, `RSRP`, `SINR`) serta skor/validasi.
- Mengklasifikasikan dan mem-parsing hasil Speedtest (`Download` / `Upload` dalam Mbps).
- Menghasilkan output `ocr_result.csv` langsung di dalam folder arsip yang dipilih.
- Tersedia antarmuka GUI (Tkinter) untuk memilih CPU, GPU seimbang, atau GPU maksimal; mode GPU mengatur batch OCR dan jumlah worker arsip.
- Opsi CLI: `--folder`, `--workers`, `--device`, `--gpu-mode`, `--no-pause`, dan `--version`.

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
Jalankan `Start OCR HC.bat` (klik dua kali atau melalui Command Prompt), lalu pilih `1` untuk Processor (CPU), `2` untuk GPU seimbang (batch 16), atau `3` untuk GPU maksimal (batch 32). Mode maksimal memproses beberapa arsip untuk memberi GPU lebih banyak pekerjaan; utilisasi semua CUDA core tidak bisa dipaksa konstan dan bergantung pada ukuran/banyaknya teks. GPU memerlukan PyTorch CUDA yang mendukung kartu NVIDIA tersebut.

### Melalui Terminal / CLI
```bash
pip install -r requirements.txt
python "OCR HC.py"
```

Atau dengan argumen CLI langsung tanpa popup GUI:
```bash
python "OCR HC.py" --folder "D:\Path\Ke\Folder\Arsip" --device cuda --gpu-mode max --no-pause
```

Dialog pembuka menyediakan pilihan **Processor (CPU)** atau **NVIDIA GPU (CUDA)** dengan mode seimbang/maksimal. Mode seimbang menggunakan batch pengenalan 16 dan hingga 4 archive worker; mode maksimal memakai batch 32 dan hingga 8 worker. Di CLI, gunakan `--device cpu` atau `--device cuda --gpu-mode max`; pilihan `--gpu-mode balanced` memakai setelan seimbang. `--device cuda` menampilkan error bila CUDA tidak tersedia atau GPU tidak didukung build PyTorch. `--device auto` memilih CUDA bila tes kernel berhasil dan CPU jika tidak. Bobot model EasyOCR diunduh pada pemakaian pertama.

## Build Executable (Opsional)

Untuk membuat executable standalone menggunakan PyInstaller:
```bash
pip install pyinstaller
pyinstaller "OCR HC.spec"
```
