# nama_aplikasi_diagnosis/knowledge_base.py

import mysql.connector
from config import DB_CONFIG, MB_DEFAULT_PER_ATURAN
import sys 

def get_db_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"ERROR DB CONNECTION: Gagal menghubungkan ke database: {err}", file=sys.stderr)
        print("Pastikan server MySQL berjalan dan konfigurasi DB_CONFIG di config.py sudah benar.", file=sys.stderr)
        return None

def load_symptoms_data():
    conn = get_db_connection()
    if not conn:
        return {}, {}
    
    peta_gejala_nama_ke_id = {}
    peta_gejala_id_ke_detail = {}

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id_gejala, kode_gejala, gejala FROM gejala")
        for row in cursor.fetchall():
            peta_gejala_nama_ke_id[row['gejala'].lower().strip()] = row['id_gejala']
            peta_gejala_id_ke_detail[row['id_gejala']] = {
                'kode': row['kode_gejala'],
                'nama': row['gejala']
            }
        return peta_gejala_nama_ke_id, peta_gejala_id_ke_detail
    except mysql.connector.Error as err:
        print(f"Error memuat gejala: {err}", file=sys.stderr)
        return {}, {}
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

def load_diseases_data():
    conn = get_db_connection()
    if not conn:
        return {}

    peta_penyakit = {}
    try:
        cursor = conn.cursor(dictionary=True)
        # SELECT tanpa kode_penyakit
        cursor.execute("SELECT id_penyakit, nama_penyakit, deskripsi, solusi FROM penyakit")
        for row in cursor.fetchall():
            peta_penyakit[row['id_penyakit']] = {
                'nama': row['nama_penyakit'],
                'deskripsi': row['deskripsi'],
                'solusi': row['solusi'],
                'gejala_ids': [], 
                'aturan_gejala': {} 
            }
        return peta_penyakit
    except mysql.connector.Error as err:
        print(f"Error memuat penyakit: {err}", file=sys.stderr)
        return {}
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

def load_rules_data(peta_penyakit, peta_gejala_id_ke_detail_param):
    """Memuat semua aturan dan mengisi gejala serta MB default untuk penyakit."""
    conn = get_db_connection()
    if not conn:
        return peta_penyakit, 0

    jumlah_total_aturan_di_db = 0
    hitung_aturan_per_penyakit = {}

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id_aturan, id_penyakit, id_gejala FROM aturan")
        list_aturan_db = cursor.fetchall()
        jumlah_total_aturan_di_db = len(list_aturan_db)

        for aturan_db in list_aturan_db:
            id_penyakit = aturan_db['id_penyakit']
            id_gejala = aturan_db['id_gejala']
            if id_penyakit in peta_penyakit:
                if id_gejala not in peta_penyakit[id_penyakit]['gejala_ids']:
                     peta_penyakit[id_penyakit]['gejala_ids'].append(id_gejala)
                
                # Gunakan peta_gejala_id_ke_detail_param yang dilewatkan
                if id_gejala in peta_gejala_id_ke_detail_param: 
                    peta_penyakit[id_penyakit]['aturan_gejala'][id_gejala] = {'mb': MB_DEFAULT_PER_ATURAN, 'md': 0.0} 
                else:
                    print(f"Peringatan: Aturan (id_penyakit={id_penyakit}, id_gejala={id_gejala}) merujuk ke gejala yang tidak ditemukan di KB.", file=sys.stderr)

                hitung_aturan_per_penyakit[id_penyakit] = hitung_aturan_per_penyakit.get(id_penyakit, 0) + 1
        
        for id_penyakit_loop in peta_penyakit:
            peta_penyakit[id_penyakit_loop]['total_gejala_pendefinisi'] = len(peta_penyakit[id_penyakit_loop]['gejala_ids'])
            peta_penyakit[id_penyakit_loop]['jumlah_aturan'] = hitung_aturan_per_penyakit.get(id_penyakit_loop, 0)

        return peta_penyakit, jumlah_total_aturan_di_db
    except mysql.connector.Error as err:
        print(f"Error memuat aturan: {err}", file=sys.stderr)
        return peta_penyakit, 0
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

class KnowledgeBase:
    def __init__(self):
        print("KnowledgeBase: Memulai pemuatan data dari database...")
        self.peta_gejala_nama_ke_id, self.peta_gejala_id_ke_detail = load_symptoms_data()
        self.kamus_penyakit = load_diseases_data() 
        if self.kamus_penyakit:
            self.kamus_penyakit, self.jumlah_total_aturan_di_db = load_rules_data(self.kamus_penyakit, self.peta_gejala_id_ke_detail) 
        else:
            self.jumlah_total_aturan_di_db = 0 
        
        if not self.peta_gejala_id_ke_detail or not self.kamus_penyakit or self.jumlah_total_aturan_di_db == 0:
            print("Peringatan: KnowledgeBase mungkin tidak sepenuhnya dimuat.")
            if not self.peta_gejala_id_ke_detail:
                print("- Data gejala gagal dimuat.")
            if not self.kamus_penyakit:
                print("- Data penyakit gagal dimuat.")
            if self.jumlah_total_aturan_di_db == 0:
                print("- Data aturan gagal dimuat atau tidak ada aturan.")
            self.kb_berhasil_dimuat = False
        else:
            print("KnowledgeBase: Data berhasil dimuat.")
            self.kb_berhasil_dimuat = True

    def dapatkan_id_gejala(self, nama_gejala_input):
        return self.peta_gejala_nama_ke_id.get(nama_gejala_input.lower().strip())

    def dapatkan_detail_gejala(self, id_gejala_input):
        return self.peta_gejala_id_ke_detail.get(id_gejala_input)

    def dapatkan_detail_penyakit(self, id_penyakit_input):
        return self.kamus_penyakit.get(id_penyakit_input)

    def dapatkan_semua_penyakit_dengan_aturannya(self):
        return {
            id_penyakit: {
                'gejala_ids': data['gejala_ids'],
                'total_gejala_pendefinisi': data['total_gejala_pendefinisi'],
                'jumlah_aturan': data.get('jumlah_aturan', 0),
                'aturan_gejala': data.get('aturan_gejala', {}) 
            }
            for id_penyakit, data in self.kamus_penyakit.items() if data['gejala_ids']
        }
        
    def dapatkan_semua_gejala_untuk_form(self):
        daftar_gejala_form = []
        if not self.peta_gejala_id_ke_detail:
            return []
            
        for id_gejala, detail in self.peta_gejala_id_ke_detail.items():
            daftar_gejala_form.append({'id': id_gejala, 'nama': detail['nama'], 'kode': detail['kode']})
        
        return sorted(daftar_gejala_form, key=lambda x: x['nama'])