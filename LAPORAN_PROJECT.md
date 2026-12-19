# LAPORAN PROJECT
## SISTEM INFORMASI MANAJEMEN KOS “KOSKITA”

### 1. Pendahuluan
Manajemen kos membutuhkan pencatatan kamar, harga sewa, data penyewa, pemesanan, dan laporan. Jika semua dicatat secara manual, data dapat tercecer dan proses pencarian informasi menjadi lambat. Karena itu dibuat aplikasi KosKita untuk membantu pengelolaan data kos melalui website sederhana.

### 2. Tujuan
1. Memudahkan pengelola menampilkan informasi kamar kos.
2. Memudahkan admin menambah, mengubah, dan menghapus data kamar.
3. Menyediakan proses pemesanan dan checkout kamar.
4. Membantu admin memantau pemesanan dan melihat laporan.

### 3. Teknologi
- Bahasa pemrograman: Python 3.
- Framework web: Flask.
- Database: SQLite.
- Antarmuka: HTML dan CSS.
- Editor yang disarankan: Visual Studio Code.
- Pengelolaan kode: Git dan GitHub.

### 4. Fitur Aplikasi
1. **Landing page:** menampilkan daftar kamar, lokasi, harga, deskripsi, dan status.
2. **Login:** admin masuk menggunakan username dan password.
3. **Input data:** admin dapat menambahkan data kamar.
4. **CRUD:** admin dapat melihat, menambahkan, mengubah, dan menghapus data kamar.
5. **Pemesanan/checkout:** calon penyewa mengisi nama, nomor telepon, dan durasi sewa.
6. **Dashboard:** menampilkan jumlah kamar, kamar tersedia, jumlah pemesanan, dan pendapatan yang dikonfirmasi.
7. **Laporan:** menampilkan daftar pemesanan dan rekap nilai pemesanan serta pendapatan terkonfirmasi.

### 5. Alur Penggunaan
1. Pengunjung membuka halaman utama.
2. Pengunjung memilih kamar berstatus “Tersedia”.
3. Pengunjung mengisi formulir checkout.
4. Sistem menghitung total biaya berdasarkan harga kamar dikali durasi sewa.
5. Data pemesanan disimpan ke database dan status kamar menjadi “Terisi”.
6. Admin login untuk memeriksa pemesanan dan memperbarui status.
7. Admin membuka halaman laporan untuk melihat rekap data.

### 6. Rancangan Database
- **users:** menyimpan akun admin.
- **rooms:** menyimpan nama kamar, lokasi, harga, status, dan deskripsi.
- **bookings:** menyimpan penyewa, kamar yang dipesan, nomor telepon, durasi, total biaya, tanggal, dan status pemesanan.

### 7. Pengujian Fungsional
| No. | Pengujian | Hasil yang diharapkan |
|---|---|---|
| 1 | Membuka landing page | Daftar kamar ditampilkan |
| 2 | Login dengan akun demo | Masuk ke dashboard |
| 3 | Menambah data kamar | Data baru tampil di daftar kamar |
| 4 | Mengedit data kamar | Perubahan tersimpan |
| 5 | Menghapus kamar yang belum dipesan | Data kamar terhapus |
| 6 | Checkout kamar tersedia | Pemesanan tersimpan dan kamar menjadi terisi |
| 7 | Mengubah status pemesanan | Status tersimpan |
| 8 | Membuka laporan | Rekap pemesanan ditampilkan |

### 8. Kesimpulan
KosKita merupakan aplikasi web sederhana untuk membantu pengelolaan kamar kos. Aplikasi sudah mencakup halaman utama, login admin, pengelolaan data kamar, checkout, dashboard, dan laporan. Aplikasi dapat dikembangkan lebih lanjut dengan pembayaran online, unggah foto kamar, pencarian kamar, serta keamanan akun yang lebih baik.

### 9. Identitas Pengembang
Nama: ........................................  
NIM: .........................................  
Kelas/Rombel: ................................  
Mata Kuliah: Rekayasa Perangkat Lunak (RPL)
