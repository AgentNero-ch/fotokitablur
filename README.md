# Foto Gue Blur

Buka kamera, tunjukkin **2 jari** ke kamera → frame otomatis jadi blur. Tunjukkin jari lain atau tutup tangan → blur hilang.

## Yang Dibutuhkan

- Laptop/PC dengan **webcam** (bawaan atau external)
- **Python 3.9+** (cek di bawah cara install kalau belum punya)

## Install Python (kalau belum punya)

### Windows

1. Buka https://www.python.org/downloads/
2. Klik **"Download Python 3.x.x"** (yang terbaru)
3. Jalankan installer
4. **PENTING:** centang ☑ **"Add Python to PATH"** di bagian bawah installer
5. Klik **"Install Now"**
6. Buka **Command Prompt** (ketik `cmd` di Start Menu), lalu ketik:
   ```bash
   python --version
   ```
   Kalau muncul `Python 3.x.x` berarti berhasil.

### macOS

1. Buka **Terminal** (ketik "Terminal" di Spotlight)
2. Cek sudah ada Python belum:
   ```bash
   python3 --version
   ```
3. Kalau belum ada, install [Homebrew](https://brew.sh/) dulu:
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
4. Lalu install Python:
   ```bash
   brew install python
   ```

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

## Cara Install & Jalankan

### 1. Download project ini

**Option A — Git clone (kalau sudah install git):**
```bash
git clone https://github.com/AgentNero-ch/fotokitablur.git
cd fotokitablur
```

**Option B — Download ZIP:**
1. Klik tombol hijau **"Code"** di atas → **"Download ZIP"**
2. Extract ZIP-nya
3. Buka folder `fotokitablur` di Command Prompt / Terminal

### 2. Buat virtual environment (biar ga kotor)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

Kalau berhasil, di awal command line ada tulisan `(venv)`.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Kalau `pip` ga ketemu, coba pakai `pip3`:
```bash
pip3 install -r requirements.txt
```

### 4. Jalankan

```bash
python main.py
```

Kalau `python` ga ketemu di Windows, coba pakai `python3`:
```bash
python3 main.py
```

Muncul window kamera → tunjukkin 2 jari → frame jadi blur!

Tekan **q** untuk keluar.

## Cara Kerja

1. Kamera ambil frame secara realtime
2. MediaPipe deteksi posisi tangan & jari
3. Kalau terdeteksi **2 jari terangkat** → frame di-blur pakai Gaussian Blur
4. Kalau bukan 2 jari → frame normal

## Troubleshooting

### "python is not recognized as internal or external command"
Python belum di-add ke PATH. Install ulang Python, centang **"Add Python to PATH"**.

### "No module named 'cv2'"
```bash
pip install opencv-python
```

### "No module named 'mediapipe'"
```bash
pip install mediapipe
```

### Kamera ga muncul / hitam
- Pastikan webcam nyala dan ga dipakai app lain (Zoom, Teams, dll)
- Coba ganti `cv2.VideoCapture(0)` ke `cv2.VideoCapture(1)` di `main.py`

### MediaPipe bilang model ga ketemu
Pastikan file `hand_landmarker.task` ada di folder yang sama dengan `main.py`.

### macOS bilang "camera not authorized"
**System Preferences** → **Privacy & Security** → **Camera** → centang Terminal / Python.
