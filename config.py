# nama_aplikasi_diagnosis/config.py

DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '', # Sesuaikan dengan password database Anda
    'database': 'db_datapenyakit'
}

# Parameter AI
FORWARD_CHAINING_THRESHOLD = 0.3
NAIVE_BAYES_LAPLACE_SMOOTHING = 0.1

# Certainty Factor (CF)
# Nilai Measure of Belief (MB) default untuk setiap aturan IF gejala THEN penyakit
# Ini adalah asumsi karena DB tidak memiliki kolom CF per aturan.
# Jika aturan (gejala) ada untuk penyakit, MB-nya ini. MD diasumsikan 0.
MB_DEFAULT_PER_ATURAN = 0.7 

# Output Filtering
FINAL_DIAGNOSIS_MATCH_THRESHOLD = 0.75