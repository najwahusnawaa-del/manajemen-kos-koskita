# KosKita — Sistem Manajemen Kos

Aplikasi web untuk proyek RPL bertema Manajemen Kos. Dibuat menggunakan Python Flask dan database SQLite.

## Fitur
- Landing page dengan daftar kamar dan harga.
- Login admin.
- Input, lihat, update, dan hapus data kamar.
- Pemesanan/checkout kamar dengan nama penyewa, nomor telepon, dan durasi sewa.
- Dashboard ringkasan kamar, pemesanan, dan pendapatan yang dikonfirmasi.
- Admin dapat memperbarui status pemesanan.
- Laporan pemesanan dan tombol cetak / simpan PDF.

## Persyaratan
- Python 3.10 atau lebih baru
- Browser web

## Cara menjalankan di VS Code
1. Ekstrak ZIP project ini.
2. Buka folder `manajemen_kos_project` di Visual Studio Code.
3. Buka Terminal > New Terminal.
4. Buat virtual environment (opsional tetapi disarankan):
   - Windows: `python -m venv .venv`
   - Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
   - macOS/Linux: `source .venv/bin/activate`
5. Instal dependensi: `pip install -r requirements.txt`
6. Jalankan aplikasi: `python app.py`
7. Buka browser di `http://127.0.0.1:5000`.

## Login demo
- Username: `admin`
- Password: `admin123`

Database `manajemen_kos.db` akan dibuat otomatis saat aplikasi pertama kali dijalankan.

## Struktur folder
- `app.py` — route, logika aplikasi, CRUD, dan koneksi database.
- `templates/` — halaman HTML.
- `static/style.css` — desain antarmuka.
- `requirements.txt` — dependensi.
- `LAPORAN_PROJECT.md` — contoh laporan proyek.

## Catatan keamanan
Akun demo menggunakan password sederhana agar mudah untuk demonstrasi kelas. Untuk penggunaan nyata, gunakan hash password, secret key dari environment, validasi yang lebih kuat, dan perlindungan CSRF.
