from config import *

DAFTAR_ATURAN_MANUAL = [
    {
        "id_aturan_manual": "R001",
        "nama_aturan": "Aturan Indikasi Flu Biasa",
        "kondisi_gejala_ids": [1, 2, 4, 5],
        "id_penyakit_hasil": 1,
        "mb_aturan": MB_ATURAN_FLU_BIASA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi ringan saluran pernapasan atas akibat virus"
    },
    {
        "id_aturan_manual": "R002",
        "nama_aturan": "Aturan Indikasi ISPA Akut",
        "kondisi_gejala_ids": [1, 2, 4, 6, 10],
        "id_penyakit_hasil": 2,
        "mb_aturan": MB_ATURAN_ISPA_AKUT,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi serius saluran pernapasan atas atau bawah, berlangsung ≤14 hari"
    },
    {
        "id_aturan_manual": "R003",
        "nama_aturan": "Aturan Indikasi Faringitis",
        "kondisi_gejala_ids": [3, 4, 9],
        "id_penyakit_hasil": 3,
        "mb_aturan": MB_ATURAN_FARINGITIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang tenggorokan bagian belakang"
    },
    {
        "id_aturan_manual": "R004",
        "nama_aturan": "Aturan Indikasi Bronkitis",
        "kondisi_gejala_ids": [1, 11, 10],
        "id_penyakit_hasil": 4,
        "mb_aturan": MB_ATURAN_BRONKITIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang pada saluran utama paru-paru (bronkus)"
    },
    {
        "id_aturan_manual": "R005",
        "nama_aturan": "Aturan Indikasi Asma",
        "kondisi_gejala_ids": [16, 18],
        "id_penyakit_hasil": 5,
        "mb_aturan": MB_ATURAN_ASMA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Penyakit kronis pada saluran pernapasan"
    },
    {
        "id_aturan_manual": "R006",
        "nama_aturan": "Aturan Indikasi Pneumonia",
        "kondisi_gejala_ids": [4, 10],
        "id_penyakit_hasil": 6,
        "mb_aturan": MB_ATURAN_PNEUMONIA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi paru-paru akibat bakteri atau virus"
    },
    {
        "id_aturan_manual": "R007",
        "nama_aturan": "Aturan Indikasi TBC",
        "kondisi_gejala_ids": [17, 10],
        "id_penyakit_hasil": 7,
        "mb_aturan": MB_ATURAN_TBC,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi Mycobacterium tuberculosis pada paru"
    },
    {
        "id_aturan_manual": "R008",
        "nama_aturan": "Aturan Indikasi Sinusitis",
        "kondisi_gejala_ids": [14, 15],
        "id_penyakit_hasil": 8,
        "mb_aturan": MB_ATURAN_SINUSITIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Peradangan sinus akibat infeksi virus/bakteri"
    },
    {
        "id_aturan_manual": "R009",
        "nama_aturan": "Aturan Indikasi COVID-19",
        "kondisi_gejala_ids": [19, 23],
        "id_penyakit_hasil": 9,
        "mb_aturan": MB_ATURAN_COVID-19,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi virus corona"
    },
    {
        "id_aturan_manual": "R010",
        "nama_aturan": "Aturan Indikasi Alergi Debu",
        "kondisi_gejala_ids": [14, 26],
        "id_penyakit_hasil": 10,
        "mb_aturan": MB_ATURAN_ALERGI_DEBU,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Reaksi imun terhadap partikel debu"
    },
    {
        "id_aturan_manual": "R011",
        "nama_aturan": "Aturan Indikasi Radang Amandel",
        "kondisi_gejala_ids": [27, 3],
        "id_penyakit_hasil": 11,
        "mb_aturan": MB_ATURAN_RADANG_AMANDEL,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Pembengkakan amandel akibat infeksi"
    },
    {
        "id_aturan_manual": "R012",
        "nama_aturan": "Aturan Indikasi Influenza",
        "kondisi_gejala_ids": [13],
        "id_penyakit_hasil": 12,
        "mb_aturan": MB_ATURAN_INFLUENZA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi virus flu musiman"
    },
    {
        "id_aturan_manual": "R013",
        "nama_aturan": "Aturan Indikasi Pneumotoraks",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 13,
        "mb_aturan": MB_ATURAN_PNEUMOTORAKS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Kolaps paru-paru akibat udara bocor"
    },
    {
        "id_aturan_manual": "R014",
        "nama_aturan": "Aturan Indikasi Laringitis",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 14,
        "mb_aturan": MB_ATURAN_LARINGITIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang pita suara"
    },
    {
        "id_aturan_manual": "R015",
        "nama_aturan": "Aturan Indikasi Batuk Rejan",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 15,
        "mb_aturan": MB_ATURAN_BATUK_REJAN,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi bakteri Bordetella pertussis"
    },
    {
        "id_aturan_manual": "R016",
        "nama_aturan": "Aturan Indikasi Polip Hidung",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 16,
        "mb_aturan": MB_ATURAN_POLIP_HIDUNG,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Pertumbuhan jaringan di saluran hidung"
    },
    {
        "id_aturan_manual": "R017",
        "nama_aturan": "Aturan Indikasi Rhinitis",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 17,
        "mb_aturan": MB_ATURAN_RHINITIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang mukosa hidung"
    },
    {
        "id_aturan_manual": "R018",
        "nama_aturan": "Aturan Indikasi Bronkopneumonia",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 18,
        "mb_aturan": MB_ATURAN_BRONKOPNEUMONIA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Kombinasi bronkitis dan pneumonia"
    },
    {
        "id_aturan_manual": "R019",
        "nama_aturan": "Aturan Indikasi Aspergillosis",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 19,
        "mb_aturan": MB_ATURAN_ASPERGILLOSIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi jamur pada paru"
    },
    {
        "id_aturan_manual": "R020",
        "nama_aturan": "Aturan Indikasi Amandel Kronis",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 20,
        "mb_aturan": MB_ATURAN_AMANDEL_KRONIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang amandel yang terjadi berulang atau berlangsung lama."
    },
    {
        "id_aturan_manual": "R021",
        "nama_aturan": "Aturan Indikasi Emfisema Paru",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 21,
        "mb_aturan": MB_ATURAN_EMFISEMA_PARU,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Kerusakan kantung udara (alveoli) di paru-paru akibat merokok."
    },
    {
        "id_aturan_manual": "R022",
        "nama_aturan": "Aturan Indikasi Infeksi Saluran Napas Atas",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 22,
        "mb_aturan": MB_ATURAN_INFEKSI_SALURAN_NAPAS_ATAS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi virus atau bakteri pada hidung, tenggorokan, dan laring."
    },
    {
        "id_aturan_manual": "R023",
        "nama_aturan": "Aturan Indikasi Hipersensitivitas Debu",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 23,
        "mb_aturan": MB_ATURAN_HIPERSENSITIVITAS_DEBU,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Reaksi alergi akibat paparan debu berlebih."
    },
    {
        "id_aturan_manual": "R024",
        "nama_aturan": "Aturan Indikasi Fibrosis Paru",
        "kondisi_gejala_ids": [],
        "id_penyakit_hasil": 24,
        "mb_aturan": MB_ATURAN_FIBROSIS_PARU,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Jaringan parut pada paru-paru yang menyebabkan kesulitan bernapas."
    },
    {
        "id_aturan_manual": "R025",
        "nama_aturan": "Aturan Indikasi Otitis Media",
        "kondisi_gejala_ids": [29],
        "id_penyakit_hasil": 25,
        "mb_aturan": MB_ATURAN_OTITIS_MEDIA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi pada telinga tengah akibat bakteri/virus."
    },
    {
        "id_aturan_manual": "R026",
        "nama_aturan": "Aturan Indikasi Anosmia",
        "kondisi_gejala_ids": [30],
        "id_penyakit_hasil": 26,
        "mb_aturan": MB_ATURAN_ANOSMIA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Kehilangan penciuman karena infeksi virus atau trauma."
    },
    {
        "id_aturan_manual": "R027",
        "nama_aturan": "Aturan Indikasi Sleep Apnea",
        "kondisi_gejala_ids": [31],
        "id_penyakit_hasil": 27,
        "mb_aturan": MB_ATURAN_SLEEP_APNEA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Gangguan tidur akibat henti napas sesaat."
    },
    {
        "id_aturan_manual": "R028",
        "nama_aturan": "Aturan Indikasi Hipoksia",
        "kondisi_gejala_ids": [18],
        "id_penyakit_hasil": 28,
        "mb_aturan": MB_ATURAN_HIPOKSIA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Kekurangan oksigen dalam jaringan tubuh."
    },
    {
        "id_aturan_manual": "R029",
        "nama_aturan": "Aturan Indikasi Edema Paru",
        "kondisi_gejala_ids": [32],
        "id_penyakit_hasil": 29,
        "mb_aturan": MB_ATURAN_EDEMA_PARU,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Penumpukan cairan di paru-paru."
    },
    {
        "id_aturan_manual": "R030",
        "nama_aturan": "Aturan Indikasi Tuberkulosis Laring",
        "kondisi_gejala_ids": [3, 9],
        "id_penyakit_hasil": 30,
        "mb_aturan": MB_ATURAN_TUBERKULOSIS_LARING,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi TBC pada pita suara/larynx."
    },
    {
        "id_aturan_manual": "R031",
        "nama_aturan": "Aturan Indikasi Kanker Paru",
        "kondisi_gejala_ids": [10, 18],
        "id_penyakit_hasil": 31,
        "mb_aturan": MB_ATURAN_KANKER_PARU,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Pertumbuhan sel abnormal di paru-paru."
    },
    {
        "id_aturan_manual": "R032",
        "nama_aturan": "Aturan Indikasi Pleuritis",
        "kondisi_gejala_ids": [33],
        "id_penyakit_hasil": 32,
        "mb_aturan": MB_ATURAN_PLEURITIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang selaput paru (pleura)."
    },
    {
        "id_aturan_manual": "R033",
        "nama_aturan": "Aturan Indikasi Asidosis Respiratorik",
        "kondisi_gejala_ids": [10],
        "id_penyakit_hasil": 33,
        "mb_aturan": MB_ATURAN_ASIDOSIS_RESPIRATORIK,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Kelebihan karbon dioksida karena gangguan napas."
    },
    {
        "id_aturan_manual": "R034",
        "nama_aturan": "Aturan Indikasi Rhinosinusitis Kronis",
        "kondisi_gejala_ids": [14, 15],
        "id_penyakit_hasil": 34,
        "mb_aturan": MB_ATURAN_RHINOSINUSITIS_KRONIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang sinus jangka panjang."
    },
    {
        "id_aturan_manual": "R035",
        "nama_aturan": "Aturan Indikasi Hiperinflasi Paru",
        "kondisi_gejala_ids": [34],
        "id_penyakit_hasil": 35,
        "mb_aturan": MB_ATURAN_HIPERINFLASI_PARU,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Penumpukan udara berlebih di paru-paru akibat COPD atau asma."
    },
    {
        "id_aturan_manual": "R036",
        "nama_aturan": "Aturan Indikasi Sarkoidosis",
        "kondisi_gejala_ids": [35],
        "id_penyakit_hasil": 36,
        "mb_aturan": MB_ATURAN_SARKOIDOSIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Pertumbuhan jaringan granuloma di paru atau organ lain."
    },
    {
        "id_aturan_manual": "R037",
        "nama_aturan": "Aturan Indikasi Asfiksia",
        "kondisi_gejala_ids": [36],
        "id_penyakit_hasil": 37,
        "mb_aturan": MB_ATURAN_ASFIKSIA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Kondisi kekurangan oksigen ekstrem karena sumbatan atau cedera."
    },
    {
        "id_aturan_manual": "R038",
        "nama_aturan": "Aturan Indikasi Rinitis Alergi",
        "kondisi_gejala_ids": [37],
        "id_penyakit_hasil": 38,
        "mb_aturan": MB_ATURAN_RINITIS_ALERGI,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Radang hidung karena reaksi alergi."
    },
    {
        "id_aturan_manual": "R039",
        "nama_aturan": "Aturan Indikasi Hidung Mimisan Kronis",
        "kondisi_gejala_ids": [38],
        "id_penyakit_hasil": 39,
        "mb_aturan": MB_ATURAN_HIDUNG_MIMISAN_KRONIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Perdarahan hidung yang berulang."
    },
    {
        "id_aturan_manual": "R040",
        "nama_aturan": "Aturan Indikasi Pneumokoniosis",
        "kondisi_gejala_ids": [18],
        "id_penyakit_hasil": 40,
        "mb_aturan": MB_ATURAN_PNEUMOKONIOSIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Penyakit paru akibat paparan debu industri jangka panjang."
    },
    {
        "id_aturan_manual": "R041",
        "nama_aturan": "Aturan Indikasi Laringotrakeitis",
        "kondisi_gejala_ids": [10],
        "id_penyakit_hasil": 41,
        "mb_aturan": MB_ATURAN_LARINGOTRAKEITIS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Infeksi virus menyebabkan pembengkakan laring dan trakea."
    },
    {
        "id_aturan_manual": "R042",
        "nama_aturan": "Aturan Indikasi Edema Laring",
        "kondisi_gejala_ids": [12],
        "id_penyakit_hasil": 42,
        "mb_aturan": MB_ATURAN_EDEMA_LARING,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Pembengkakan pada pita suara karena alergi atau iritasi."
    },
    {
        "id_aturan_manual": "R043",
        "nama_aturan": "Aturan Indikasi Trakeomalasia",
        "kondisi_gejala_ids": [10],
        "id_penyakit_hasil": 43,
        "mb_aturan": MB_ATURAN_TRAKEOMALASIA,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Trakea melemah dan mudah kolaps saat bernapas."
    },
    {
        "id_aturan_manual": "R044",
        "nama_aturan": "Aturan Indikasi Hemotoraks",
        "kondisi_gejala_ids": [18],
        "id_penyakit_hasil": 44,
        "mb_aturan": MB_ATURAN_HEMOTORAKS,
        "md_aturan": 0.0,
        "penjelasan_aturan_logis": "Darah masuk ke rongga dada akibat trauma atau TBC."
    },
]
