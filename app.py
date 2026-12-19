from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from functools import wraps
from pathlib import Path

app = Flask(__name__)
app.secret_key = "ganti-dengan-secret-key-anda"
DB_PATH = Path(__file__).with_name("manajemen_kos.db")

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'admin'
        );
        CREATE TABLE IF NOT EXISTS rooms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            location TEXT NOT NULL,
            price INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'Tersedia',
            description TEXT DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            room_id INTEGER NOT NULL,
            tenant_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            duration INTEGER NOT NULL,
            total INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'Menunggu',
            FOREIGN KEY(user_id) REFERENCES users(id),
            FOREIGN KEY(room_id) REFERENCES rooms(id)
        );
        """)
        if not con.execute("SELECT id FROM users WHERE username='admin'").fetchone():
            con.execute("INSERT INTO users(username,password,role) VALUES(?,?,?)",
                        ("admin", "admin123", "admin"))
        if con.execute("SELECT COUNT(*) FROM rooms").fetchone()[0] == 0:
            con.executemany(
                "INSERT INTO rooms(name,location,price,status,description) VALUES(?,?,?,?,?)",
                [
                    ("Kamar Mawar", "Lantai 1", 750000, "Tersedia", "Kamar nyaman dengan ventilasi."),
                    ("Kamar Melati", "Lantai 2", 900000, "Tersedia", "Kamar lebih luas, dekat dapur."),
                    ("Kamar Anggrek", "Lantai 2", 850000, "Terisi", "Kamar dengan jendela besar.")
                ])

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Silakan login terlebih dahulu.", "warning")
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/")
def index():
    with db() as con:
        rooms = con.execute("SELECT * FROM rooms ORDER BY id DESC").fetchall()
    return render_template("index.html", rooms=rooms)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        with db() as con:
            user = con.execute("SELECT * FROM users WHERE username=? AND password=?",
                                (username, password)).fetchone()
        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash("Login berhasil.", "success")
            return redirect(url_for("dashboard"))
        flash("Username atau password salah.", "danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Anda telah logout.", "info")
    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    with db() as con:
        total_rooms = con.execute("SELECT COUNT(*) FROM rooms").fetchone()[0]
        available = con.execute("SELECT COUNT(*) FROM rooms WHERE status='Tersedia'").fetchone()[0]
        total_bookings = con.execute("SELECT COUNT(*) FROM bookings").fetchone()[0]
        revenue = con.execute("SELECT COALESCE(SUM(total),0) FROM bookings WHERE status='Dikonfirmasi'").fetchone()[0]
        bookings = con.execute("""SELECT b.*, r.name AS room_name FROM bookings b
                                  JOIN rooms r ON r.id=b.room_id ORDER BY b.id DESC""").fetchall()
    return render_template("dashboard.html", total_rooms=total_rooms, available=available,
                           total_bookings=total_bookings, revenue=revenue, bookings=bookings)

@app.route("/rooms")
@login_required
def rooms():
    with db() as con:
        rows = con.execute("SELECT * FROM rooms ORDER BY id DESC").fetchall()
    return render_template("rooms.html", rooms=rows)

@app.route("/rooms/add", methods=["GET", "POST"])
@login_required
def add_room():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()
        try:
            price = int(request.form.get("price", "0"))
        except ValueError:
            price = 0
        status = request.form.get("status", "Tersedia")
        if not name or not location or price <= 0:
            flash("Nama, lokasi, dan harga wajib diisi dengan benar.", "danger")
        else:
            with db() as con:
                con.execute("INSERT INTO rooms(name,location,price,status,description) VALUES(?,?,?,?,?)",
                            (name, location, price, status, description))
            flash("Data kamar berhasil ditambahkan.", "success")
            return redirect(url_for("rooms"))
    return render_template("room_form.html", room=None)

@app.route("/rooms/<int:room_id>/edit", methods=["GET", "POST"])
@login_required
def edit_room(room_id):
    with db() as con:
        room = con.execute("SELECT * FROM rooms WHERE id=?", (room_id,)).fetchone()
    if not room:
        flash("Data kamar tidak ditemukan.", "danger")
        return redirect(url_for("rooms"))
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()
        try:
            price = int(request.form.get("price", "0"))
        except ValueError:
            price = 0
        status = request.form.get("status", "Tersedia")
        if not name or not location or price <= 0:
            flash("Nama, lokasi, dan harga wajib diisi dengan benar.", "danger")
        else:
            with db() as con:
                con.execute("""UPDATE rooms SET name=?,location=?,price=?,status=?,description=?
                               WHERE id=?""", (name, location, price, status, description, room_id))
            flash("Data kamar berhasil diperbarui.", "success")
            return redirect(url_for("rooms"))
    return render_template("room_form.html", room=room)

@app.route("/rooms/<int:room_id>/delete", methods=["POST"])
@login_required
def delete_room(room_id):
    with db() as con:
        used = con.execute("SELECT COUNT(*) FROM bookings WHERE room_id=?", (room_id,)).fetchone()[0]
        if used:
            flash("Kamar tidak dapat dihapus karena sudah memiliki data pemesanan.", "warning")
        else:
            con.execute("DELETE FROM rooms WHERE id=?", (room_id,))
            flash("Data kamar berhasil dihapus.", "success")
    return redirect(url_for("rooms"))

@app.route("/checkout/<int:room_id>", methods=["GET", "POST"])
def checkout(room_id):
    with db() as con:
        room = con.execute("SELECT * FROM rooms WHERE id=?", (room_id,)).fetchone()
    if not room or room["status"] != "Tersedia":
        flash("Kamar tidak tersedia untuk dipesan.", "warning")
        return redirect(url_for("index"))
    if request.method == "POST":
        tenant_name = request.form.get("tenant_name", "").strip()
        phone = request.form.get("phone", "").strip()
        try:
            duration = int(request.form.get("duration", "1"))
        except ValueError:
            duration = 0
        if not tenant_name or not phone or duration < 1 or duration > 24:
            flash("Isi semua data dengan benar. Durasi 1 sampai 24 bulan.", "danger")
            return render_template("checkout.html", room=room)
        total = room["price"] * duration
        if "user_id" not in session:
            with db() as con:
                user = con.execute("SELECT id FROM users WHERE username='admin'").fetchone()
                con.execute("""INSERT INTO bookings(user_id,room_id,tenant_name,phone,duration,total)
                               VALUES(?,?,?,?,?,?)""",
                            (user["id"], room_id, tenant_name, phone, duration, total))
                con.execute("UPDATE rooms SET status='Terisi' WHERE id=?", (room_id,))
            flash("Pemesanan berhasil dikirim. Admin dapat melihatnya setelah login.", "success")
            return redirect(url_for("index"))
        with db() as con:
            con.execute("""INSERT INTO bookings(user_id,room_id,tenant_name,phone,duration,total)
                           VALUES(?,?,?,?,?,?)""",
                        (session["user_id"], room_id, tenant_name, phone, duration, total))
            con.execute("UPDATE rooms SET status='Terisi' WHERE id=?", (room_id,))
        flash("Checkout berhasil. Kamar sekarang berstatus terisi.", "success")
        return redirect(url_for("dashboard"))
    return render_template("checkout.html", room=room)

@app.route("/bookings/<int:booking_id>/status", methods=["POST"])
@login_required
def booking_status(booking_id):
    status = request.form.get("status")
    if status not in ["Menunggu", "Dikonfirmasi", "Dibatalkan"]:
        flash("Status tidak valid.", "danger")
    else:
        with db() as con:
            booking = con.execute("SELECT room_id FROM bookings WHERE id=?", (booking_id,)).fetchone()
            if booking:
                con.execute("UPDATE bookings SET status=? WHERE id=?", (status, booking_id))
                if status == "Dibatalkan":
                    con.execute("UPDATE rooms SET status='Tersedia' WHERE id=?", (booking["room_id"],))
                elif status == "Dikonfirmasi":
                    con.execute("UPDATE rooms SET status='Terisi' WHERE id=?", (booking["room_id"],))
        flash("Status pemesanan diperbarui.", "success")
    return redirect(url_for("dashboard"))

@app.route("/report")
@login_required
def report():
    with db() as con:
        rows = con.execute("""SELECT b.*, r.name AS room_name FROM bookings b
                              JOIN rooms r ON r.id=b.room_id ORDER BY b.created_at DESC""").fetchall()
        summary = con.execute("""SELECT COUNT(*) AS jumlah,
                              COALESCE(SUM(total),0) AS nilai,
                              COALESCE(SUM(CASE WHEN status='Dikonfirmasi' THEN total ELSE 0 END),0) AS pendapatan
                              FROM bookings""").fetchone()
    return render_template("report.html", bookings=rows, summary=summary)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
