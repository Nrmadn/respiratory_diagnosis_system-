# nama_aplikasi_diagnosis/app.py

from flask import Flask, request, jsonify, render_template, redirect, url_for, flash, session, get_flashed_messages
import mysql.connector
from datetime import datetime
import re 

from diagnosis import SistemDiagnosis
from config import FINAL_DIAGNOSIS_MATCH_THRESHOLD, DB_CONFIG

app = Flask(__name__)
app.secret_key = 'your_super_secret_key_here' 

# --- Fungsi Utilitas ---
def get_db_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"ERROR DB CONNECTION: Gagal menghubungkan ke database: {err}")
        print("Pastikan server MySQL berjalan dan konfigurasi DB_CONFIG di config.py sudah benar.")
        return None

def get_flashed_messages_with_categories():
    return [(category, message) for category, message in get_flashed_messages(with_categories=True)]

def is_logged_in():
    return 'logged_in' in session and session['logged_in']

def is_admin_user():
    return 'username' in session and session['username'].upper().startswith('DR')

def is_patient_user():
    return 'username' in session and session['username'].upper().startswith('PS')

# --- Global Initialization & Handling Sistem Diagnosis (Knowledge Base) ---
try:
    sistem_diagnosis_global = SistemDiagnosis()
    if not sistem_diagnosis_global.kb_berhasil_dimuat:
        print("PERINGATAN: SistemDiagnosis gagal dimuat saat startup. Mencoba inisialisasi ulang.")
        sistem_diagnosis_global = SistemDiagnosis() 
except Exception as e:
    print(f"ERROR KRITIS: Terjadi kesalahan saat menginisialisasi SistemDiagnosis: {e}")
    sistem_diagnosis_global = None

# --- Route Otentikasi ---

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if not username or not password:
            flash('Username dan password tidak boleh kosong.', 'danger')
            return render_template('login.html', flashed_messages=get_flashed_messages_with_categories())

        conn = get_db_connection()
        if not conn:
            flash("Gagal terhubung ke database. Coba lagi nanti.", 'danger')
            return render_template('login.html', flashed_messages=get_flashed_messages_with_categories())

        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
            user = cursor.fetchone()

            if user:
                session['logged_in'] = True
                session['username'] = user['username'] 
                flash(f'Selamat datang, {username}!', 'success')

                global sistem_diagnosis_global
                if not sistem_diagnosis_global or not sistem_diagnosis_global.kb_berhasil_dimuat:
                    print("Login berhasil, mencoba menginisialisasi ulang SistemDiagnosis.")
                    sistem_diagnosis_global = SistemDiagnosis()
                    if not sistem_diagnosis_global.kb_berhasil_dimuat:
                        flash("Sistem diagnosis tidak dapat dimuat setelah login. Periksa koneksi database.", 'danger')
                        return render_template('error_kb.html', message="Sistem diagnosis tidak dapat dimuat. Silakan hubungi administrator.")

                if username.upper().startswith('DR'):
                    return redirect(url_for('admin_dashboard'))
                elif username.upper().startswith('PS'):
                    return redirect(url_for('index'))
                else:
                    flash('Awalan username tidak dikenali. Silakan login dengan benar.', 'warning')
                    return render_template('login.html', flashed_messages=get_flashed_messages_with_categories())
            else:
                flash('Username atau password salah.', 'danger')
        except mysql.connector.Error as err:
            flash(f"Error saat login: {err}", 'danger')
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
    
    return render_template('login.html', flashed_messages=get_flashed_messages_with_categories())

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()
        confirm_password = request.form['confirm_password'].strip()

        if not username or not password or not confirm_password:
            flash('Semua field harus diisi.', 'danger')
            return render_template('register.html', flashed_messages=get_flashed_messages_with_categories())

        if password != confirm_password:
            flash('Konfirmasi password tidak cocok.', 'danger')
            return render_template('register.html', flashed_messages=get_flashed_messages_with_categories())

        if not re.match(r'^(DR|PS)\d+$', username.upper()):
            flash('Format username tidak valid. Harus diawali dengan "DR" atau "PS" diikuti angka (contoh: PS1234, DR5678).', 'danger')
            return render_template('register.html', flashed_messages=get_flashed_messages_with_categories())

        conn = get_db_connection()
        if not conn:
            flash("Gagal terhubung ke database. Coba lagi nanti.", 'danger')
            return render_template('register.html', flashed_messages=get_flashed_messages_with_categories())

        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            if cursor.fetchone():
                flash('Username sudah terdaftar. Silakan gunakan username lain.', 'warning')
                return render_template('register.html', flashed_messages=get_flashed_messages_with_categories())

            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
            conn.commit()
            flash('Registrasi berhasil! Silakan login.', 'success')
            return redirect(url_for('login'))
        except mysql.connector.Error as err:
            flash(f"Error saat registrasi: {err}", 'danger')
            conn.rollback()
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    return render_template('register.html', flashed_messages=get_flashed_messages_with_categories())

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    return redirect(url_for('login'))

# --- Route Halaman Pasien (Diagnosis) ---

@app.route('/', methods=['GET'])
def index():
    if not is_logged_in() or not is_patient_user():
        flash('Anda harus login sebagai Pasien (PS) untuk mengakses halaman ini.', 'warning')
        return redirect(url_for('login'))

    global sistem_diagnosis_global
    if not sistem_diagnosis_global or not sistem_diagnosis_global.kb_berhasil_dimuat:
        print("SistemDiagnosis belum dimuat atau gagal. Mencoba memuat ulang di route index.")
        sistem_diagnosis_global = SistemDiagnosis()
        if not sistem_diagnosis_global.kb_berhasil_dimuat:
            return render_template('error_kb.html', 
                                   message="Sistem diagnosis tidak dapat dimuat karena gagal terhubung atau memuat data dari database. Silakan periksa konfigurasi database dan coba lagi.")
    
    try:
        semua_gejala = sistem_diagnosis_global.kb.dapatkan_semua_gejala_untuk_form()
        if semua_gejala is None: 
             semua_gejala = []
             print("Peringatan: Metode dapatkan_semua_gejala_untuk_form() mengembalikan None.")
    except Exception as e:
        print(f"Error saat mengambil daftar gejala untuk form: {e}")
        semua_gejala = [] 
        return render_template('error_kb.html', 
                               message=f"Gagal memuat daftar gejala untuk form: {e}. Pastikan database berjalan dan konfigurasi benar.")
        
    return render_template('index_checkbox.html', daftar_gejala=semua_gejala, flashed_messages=get_flashed_messages_with_categories())

@app.route('/diagnose_checkbox', methods=['POST'])
def diagnose_form_checkbox():
    if not is_logged_in() or not is_patient_user():
        flash('Anda harus login sebagai Pasien (PS) untuk melakukan diagnosis.', 'warning')
        return redirect(url_for('login'))

    if not sistem_diagnosis_global.kb_berhasil_dimuat:
        return render_template('error_kb.html', 
                               message="Sistem diagnosis tidak dapat dimuat. Silakan coba lagi nanti.")

    list_id_gejala_terpilih_str = request.form.getlist('id_gejala_terpilih')

    if not list_id_gejala_terpilih_str:
        semua_gejala = sistem_diagnosis_global.kb.dapatkan_semua_gejala_untuk_form()
        if semua_gejala is None: semua_gejala = []
        flash("Anda belum memilih satupun gejala. Silakan pilih minimal satu gejala.", 'warning')
        return render_template('index_checkbox.html', 
                               daftar_gejala=semua_gejala, 
                               flashed_messages=get_flashed_messages_with_categories())

    try:
        list_id_gejala_terpilih_int = [int(id_str) for id_str in list_id_gejala_terpilih_str]
    except ValueError:
        semua_gejala = sistem_diagnosis_global.kb.dapatkan_semua_gejala_untuk_form()
        if semua_gejala is None: semua_gejala = []
        flash("Terjadi kesalahan pada format ID gejala yang dikirim.", 'danger')
        return render_template('index_checkbox.html', 
                               daftar_gejala=semua_gejala, 
                               flashed_messages=get_flashed_messages_with_categories())

    hasil_diagnosis_obj = sistem_diagnosis_global.diagnosis_penyakit_by_ids(list_id_gejala_terpilih_int)
    
    gejala_terpilih_display_list = []
    for id_g in list_id_gejala_terpilih_int:
        detail_g = sistem_diagnosis_global.kb.dapatkan_detail_gejala(id_g)
        if detail_g:
            gejala_terpilih_display_list.append(detail_g['nama'])
    gejala_dipilih_str_display = ", ".join(gejala_terpilih_display_list) if gejala_terpilih_display_list else "Tidak ada gejala yang dipilih"

    return render_template('results_checkbox.html', 
                           hasil_lengkap=hasil_diagnosis_obj,
                           gejala_dipilih_str_display=gejala_dipilih_str_display,
                           flashed_messages=get_flashed_messages_with_categories())


# --- Route Halaman Admin (Dashboard & CRUD) ---

@app.route('/admin')
def admin_dashboard():
    """Menampilkan dashboard admin dengan ringkasan data."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk mengakses halaman ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return render_template('dasboard.html', jumlah_gejala=0, jumlah_penyakit=0, jumlah_aturan=0, 
                               flashed_messages=get_flashed_messages_with_categories())
    
    cursor = conn.cursor()
    jumlah_gejala = 0
    jumlah_penyakit = 0
    jumlah_aturan = 0
    try:
        cursor.execute("SELECT COUNT(*) FROM gejala")
        jumlah_gejala = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM penyakit")
        jumlah_penyakit = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM aturan")
        jumlah_aturan = cursor.fetchone()[0]
    except mysql.connector.Error as err:
        flash(f"Error saat mengambil data dashboard: {err}", 'danger')
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

    return render_template('dasboard.html', 
                           jumlah_gejala=jumlah_gejala, 
                           jumlah_penyakit=jumlah_penyakit, 
                           jumlah_aturan=jumlah_aturan,
                           flashed_messages=get_flashed_messages_with_categories())

# --- CRUD Gejala ---
@app.route('/admin/gejala', methods=['GET'])
def data_gejala():
    """Menampilkan daftar gejala dan form tambah gejala."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk mengakses halaman ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return render_template('gejala.html', gejala=[], flashed_messages=get_flashed_messages_with_categories())
    
    cursor = conn.cursor(dictionary=True)
    gejala = []
    try:
        cursor.execute("SELECT * FROM gejala ORDER BY id_gejala ASC")
        gejala = cursor.fetchall()
    except mysql.connector.Error as err:
        flash(f"Error saat memuat data gejala: {err}", 'danger')
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return render_template('gejala.html', gejala=gejala, flashed_messages=get_flashed_messages_with_categories())

@app.route('/admin/gejala/tambah', methods=['POST'])
def tambah_gejala():
    """Menambahkan gejala baru ke database."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk melakukan aksi ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return redirect(url_for('data_gejala'))
    
    kode = request.form['kode'].strip()
    nama = request.form['gejala'].strip()

    if not kode or not nama:
        flash("Kode dan Nama Gejala tidak boleh kosong.", 'danger')
        return redirect(url_for('data_gejala'))

    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO gejala (kode_gejala, gejala) VALUES (%s, %s)", (kode, nama))
        conn.commit()
        flash('Gejala berhasil ditambahkan.', 'success')
        sistem_diagnosis_global.__init__() 
    except mysql.connector.IntegrityError as err:
        flash(f"Error: Kode gejala '{kode}' sudah ada atau terjadi kesalahan integritas data.", 'danger')
        conn.rollback()
    except mysql.connector.Error as err:
        flash(f"Error saat menambahkan gejala: {err}", 'danger')
        conn.rollback()
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return redirect(url_for('data_gejala'))

@app.route('/admin/gejala/hapus/<int:id>', methods=['GET'])
def hapus_gejala(id):
    """Menghapus gejala dari database berdasarkan ID."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk melakukan aksi ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return redirect(url_for('data_gejala'))
    
    cursor = conn.cursor()
    try:
        # Hapus aturan terkait gejala ini terlebih dahulu untuk menghindari error foreign key
        cursor.execute("DELETE FROM aturan WHERE id_gejala = %s", (id,))
        conn.commit() 

        cursor.execute("DELETE FROM gejala WHERE id_gejala = %s", (id,))
        conn.commit()
        flash('Gejala berhasil dihapus.', 'success')
        sistem_diagnosis_global.__init__() 
    except mysql.connector.Error as err:
        flash(f"Error saat menghapus gejala: {err}", 'danger')
        conn.rollback()
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return redirect(url_for('data_gejala'))

# --- CRUD Penyakit ---
@app.route('/admin/penyakit', methods=['GET'])
def data_penyakit():
    """Menampilkan daftar penyakit dan form tambah penyakit."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk mengakses halaman ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return render_template('penyakit.html', penyakit=[], flashed_messages=get_flashed_messages_with_categories())
    
    cursor = conn.cursor(dictionary=True)
    penyakit = []
    try:
        # SELECT semua kolom yang relevan dari tabel penyakit
        cursor.execute("SELECT id_penyakit, nama_penyakit, deskripsi, solusi FROM penyakit ORDER BY id_penyakit ASC")
        penyakit = cursor.fetchall()
    except mysql.connector.Error as err:
        flash(f"Error saat memuat data penyakit: {err}", 'danger')
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return render_template('penyakit.html', penyakit=penyakit, flashed_messages=get_flashed_messages_with_categories())

@app.route('/admin/penyakit/tambah', methods=['POST'])
def tambah_penyakit():
    """Menambahkan penyakit baru ke database."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk melakukan aksi ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return redirect(url_for('data_penyakit'))
    
    nama = request.form['nama'].strip()
    deskripsi = request.form['deskripsi'].strip()
    solusi = request.form['solusi'].strip()

    if not nama or not deskripsi or not solusi:
        flash("Nama, Deskripsi, dan Solusi penyakit tidak boleh kosong.", 'danger')
        return redirect(url_for('data_penyakit'))

    cursor = conn.cursor()
    try:
        # INSERT data ke tabel penyakit
        cursor.execute("INSERT INTO penyakit (nama_penyakit, deskripsi, solusi) VALUES (%s, %s, %s)", (nama, deskripsi, solusi))
        conn.commit()
        flash('Penyakit berhasil ditambahkan.', 'success')
        sistem_diagnosis_global.__init__() # Re-initialize KB
    except mysql.connector.IntegrityError as err:
        flash(f"Error: Terjadi kesalahan integritas data (misalnya, jika ada batasan unik pada nama penyakit). {err}", 'danger')
        conn.rollback()
    except mysql.connector.Error as err:
        flash(f"Error saat menambahkan penyakit: {err}", 'danger')
        conn.rollback()
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return redirect(url_for('data_penyakit'))

@app.route('/admin/penyakit/hapus/<int:id>', methods=['GET'])
def hapus_penyakit(id):
    """Menghapus penyakit dari database berdasarkan ID."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk melakukan aksi ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return redirect(url_for('data_penyakit'))
    
    cursor = conn.cursor()
    try:
        # Hapus aturan terkait penyakit ini terlebih dahulu
        cursor.execute("DELETE FROM aturan WHERE id_penyakit = %s", (id,))
        conn.commit() 

        cursor.execute("DELETE FROM penyakit WHERE id_penyakit = %s", (id,))
        conn.commit()
        flash('Penyakit berhasil dihapus.', 'success')
        sistem_diagnosis_global.__init__() # Re-initialize KB
    except mysql.connector.Error as err:
        flash(f"Error saat menghapus penyakit: {err}", 'danger')
        conn.rollback()
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return redirect(url_for('data_penyakit'))

# --- CRUD Aturan ---
@app.route('/admin/aturan', methods=['GET'])
def data_aturan():
    """Menampilkan daftar aturan, daftar gejala, dan daftar penyakit untuk form tambah aturan."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk mengakses halaman ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return render_template('aturan.html', aturan=[], gejala_list=[], penyakit_list=[], 
                               flashed_messages=get_flashed_messages_with_categories())
    
    cursor = conn.cursor(dictionary=True)
    aturan = []
    gejala_list = []
    penyakit_list = []
    try:
        cursor.execute("""
            SELECT 
                aturan.id_aturan, 
                penyakit.nama_penyakit, 
                gejala.gejala, 
                aturan.id_gejala, 
                aturan.id_penyakit
            FROM aturan
            JOIN penyakit ON aturan.id_penyakit = penyakit.id_penyakit
            JOIN gejala ON aturan.id_gejala = gejala.id_gejala
            ORDER BY aturan.id_aturan ASC
        """)
        aturan = cursor.fetchall()

        cursor.execute("SELECT id_gejala, kode_gejala, gejala FROM gejala ORDER BY gejala ASC")
        gejala_list = cursor.fetchall()
        
        # Mengambil ID dan Nama Penyakit untuk dropdown
        cursor.execute("SELECT id_penyakit, nama_penyakit FROM penyakit ORDER BY nama_penyakit ASC")
        penyakit_list = cursor.fetchall()

    except mysql.connector.Error as err:
        flash(f"Error saat memuat data aturan: {err}", 'danger')
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

    return render_template('aturan.html', 
                           aturan=aturan, 
                           gejala_list=gejala_list, 
                           penyakit_list=penyakit_list,
                           flashed_messages=get_flashed_messages_with_categories())

@app.route('/admin/aturan/tambah', methods=['POST'])
def tambah_aturan():
    """Menambahkan aturan baru ke database."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk melakukan aksi ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return redirect(url_for('data_aturan'))
    
    id_penyakit = request.form['id_penyakit']
    id_gejala = request.form['id_gejala']

    if not id_penyakit or not id_gejala:
        flash("Penyakit dan Gejala harus dipilih.", 'danger')
        return redirect(url_for('data_aturan'))

    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO aturan (id_penyakit, id_gejala) VALUES (%s, %s)", (id_penyakit, id_gejala))
        conn.commit()
        flash('Aturan berhasil ditambahkan.', 'success')
        sistem_diagnosis_global.__init__()
    except mysql.connector.IntegrityError as err:
        if err.errno == 1062: 
            flash("Error: Aturan ini sudah ada.", 'warning')
        else:
            flash(f"Error saat menambahkan aturan: {err}", 'danger')
        conn.rollback()
    except mysql.connector.Error as err:
        flash(f"Error saat menambahkan aturan: {err}", 'danger')
        conn.rollback()
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return redirect(url_for('data_aturan'))

@app.route('/admin/aturan/hapus/<int:id>', methods=['GET'])
def hapus_aturan(id):
    """Menghapus aturan dari database berdasarkan ID."""
    if not is_logged_in() or not is_admin_user():
        flash('Anda harus login sebagai Admin (DR) untuk melakukan aksi ini.', 'danger')
        return redirect(url_for('login'))

    conn = get_db_connection()
    if not conn:
        flash("Gagal terhubung ke database admin.", 'danger')
        return redirect(url_for('data_aturan'))
    
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM aturan WHERE id_aturan = %s", (id,))
        conn.commit()
        flash('Aturan berhasil dihapus.', 'success')
        sistem_diagnosis_global.__init__()
    except mysql.connector.Error as err:
        flash(f"Error saat menghapus aturan: {err}", 'danger')
        conn.rollback()
    finally:
        if cursor: cursor.close()
        if conn: conn.close()
    return redirect(url_for('data_aturan'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)