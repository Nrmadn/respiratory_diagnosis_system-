# nama_aplikasi_diagnosis/diagnosis.py

from knowledge_base import KnowledgeBase
from inference_engine import MesinInferensi 
from config import FINAL_DIAGNOSIS_MATCH_THRESHOLD 

class SistemDiagnosis:
    def __init__(self):
        self.kb = KnowledgeBase()
        if not self.kb.kb_berhasil_dimuat:
            print("KRITIKAL ERROR: KnowledgeBase gagal dimuat. Sistem diagnosis mungkin tidak berfungsi.")
            self.kb_berhasil_dimuat = False
            self.mesin_inferensi = None 
        else:
            self.kb_berhasil_dimuat = True
            self.mesin_inferensi = MesinInferensi(self.kb) 
        
        if not self.kb_berhasil_dimuat:
            print("SistemDiagnosis: Gagal menginisialisasi mesin inferensi karena KB bermasalah.")

    def diagnosis_penyakit_by_ids(self, list_id_gejala_input_int):
        jejak_inferensi_lengkap = {
            "forward_chaining": [], "naive_bayes": [], "certainty_factor": []
        }

        if not self.kb_berhasil_dimuat or not self.mesin_inferensi:
            return {"status": "error_sistem", 
                    "pesan": "Sistem diagnosis tidak tersedia saat ini karena gagal memuat data.",
                    "diagnosis_final": [],
                    "gejala_tidak_dikenali": [], 
                    "gejala_diproses_ids": [str(id_g) for id_g in list_id_gejala_input_int],
                    "jejak_inferensi": jejak_inferensi_lengkap}

        if not list_id_gejala_input_int:
            return {
                "status": "input_tidak_valid", 
                "pesan": "Tidak ada ID gejala yang diterima untuk diagnosis. Silakan pilih minimal satu gejala.",
                "diagnosis_final": [], 
                "gejala_tidak_dikenali": [],
                "gejala_diproses_ids": [], 
                "jejak_inferensi": jejak_inferensi_lengkap
            }
        
        gejala_tidak_dikenali_list = [] 
        
        nama_gejala_diproses_str_list = []
        for gid in list_id_gejala_input_int:
            detail_g = self.kb.dapatkan_detail_gejala(gid)
            if detail_g:
                nama_gejala_diproses_str_list.append(detail_g['nama'])
            else:
                print(f"Peringatan: ID gejala {gid} tidak ditemukan di Knowledge Base.")
                gejala_tidak_dikenali_list.append(f"ID Gejala Tidak Dikenali ({gid})")

        return self._proses_inti_diagnosis(list_id_gejala_input_int, gejala_tidak_dikenali_list, nama_gejala_diproses_str_list)

    def _proses_inti_diagnosis(self, ids_gejala_valid_int, gejala_tdk_dikenal_list, nama_gejala_valid_str_list):
        jejak_inferensi_lengkap = {
            "forward_chaining": [], "naive_bayes": [], "certainty_factor": []
        }

        kandidat_fc, jejak_fc = self.mesin_inferensi.forward_chaining_eksplisit(ids_gejala_valid_int)
        jejak_inferensi_lengkap["forward_chaining"] = jejak_fc
        
        if not kandidat_fc:
            return {
                "status": "tidak_ada_kandidat_fc",
                "pesan": "Tidak ada penyakit kandidat yang memenuhi ambang batas kecocokan aturan berdasarkan Forward Chaining.",
                "diagnosis_final": [], "gejala_tidak_dikenali": gejala_tdk_dikenal_list,
                "gejala_diproses_ids": nama_gejala_valid_str_list, 
                "jejak_inferensi": jejak_inferensi_lengkap
            }

        hasil_nb, jejak_nb = self.mesin_inferensi.hitung_probabilitas_naive_bayes_eksplisit(kandidat_fc, ids_gejala_valid_int)
        jejak_inferensi_lengkap["naive_bayes"] = jejak_nb
        
        if not hasil_nb: 
             return {
                "status": "error_naive_bayes", 
                "pesan": "Gagal menghitung probabilitas Naive Bayes untuk kandidat penyakit.",
                "diagnosis_final": [], "gejala_tidak_dikenali": gejala_tdk_dikenal_list,
                "gejala_diproses_ids": nama_gejala_valid_str_list, 
                "jejak_inferensi": jejak_inferensi_lengkap
            }
            
        hasil_cf, jejak_cf = self.mesin_inferensi.hitung_certainty_factor_eksplisit(hasil_nb, ids_gejala_valid_int)
        jejak_inferensi_lengkap["certainty_factor"] = jejak_cf

        diagnosis_final_list = []
        for res_cf in hasil_cf:
            detail_penyakit_obj = self.kb.dapatkan_detail_penyakit(res_cf['id_penyakit'])
            if not detail_penyakit_obj:
                print(f"Peringatan: Detail penyakit tidak ditemukan untuk ID {res_cf['id_penyakit']}")
                continue

            persentase_kecocokan_aturan = res_cf.get('persentase_kecocokan_aturan', 0.0)
            
            if persentase_kecocokan_aturan >= FINAL_DIAGNOSIS_MATCH_THRESHOLD:
                skor_verbal = "Rendah"
                cf_value = res_cf.get('certainty_factor', 0.0)
                
                if cf_value > 0.8: skor_verbal = "Sangat Tinggi"
                elif cf_value > 0.6: skor_verbal = "Tinggi"
                elif cf_value > 0.4: skor_verbal = "Cukup"
                elif cf_value > 0.2: skor_verbal = "Mungkin"
                
                diagnosis_final_list.append({
                    'nama_penyakit': detail_penyakit_obj['nama'],
                    'deskripsi': detail_penyakit_obj['deskripsi'],
                    'solusi': detail_penyakit_obj['solusi'],
                    'skor_kepercayaan_cf': round(cf_value * 100, 2), 
                    'skor_kepercayaan_verbal': skor_verbal,
                    'probabilitas_naive_bayes_unnormalized': round(res_cf.get('probabilitas_naive_bayes',0.0), 6),
                    'persentase_kecocokan_aturan_fc': round(persentase_kecocokan_aturan * 100, 2)
                })
        
        if not diagnosis_final_list:
             return {
                "status": "tidak_ada_diagnosis_memenuhi_syarat",
                "pesan": f"Tidak ada penyakit yang mencapai ambang batas kecocokan aturan ({FINAL_DIAGNOSIS_MATCH_THRESHOLD*100}%) dengan gejala yang dipilih.",
                "diagnosis_final": [], "gejala_tidak_dikenali": gejala_tdk_dikenal_list,
                "gejala_diproses_ids": nama_gejala_valid_str_list, 
                "jejak_inferensi": jejak_inferensi_lengkap
            }

        return {
            "status": "sukses",
            "pesan": "Diagnosis berhasil diproses berdasarkan gejala yang dipilih.",
            "diagnosis_final": diagnosis_final_list,
            "gejala_tidak_dikenali": gejala_tdk_dikenal_list,
            "gejala_diproses_ids": nama_gejala_valid_str_list, 
            "jejak_inferensi": jejak_inferensi_lengkap
        }