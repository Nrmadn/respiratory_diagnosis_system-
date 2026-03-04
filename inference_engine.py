# nama_aplikasi_diagnosis/inference_engine.py

import math
from config import FORWARD_CHAINING_THRESHOLD, NAIVE_BAYES_LAPLACE_SMOOTHING

class MesinInferensi: 
    def __init__(self, knowledge_base_input):
        self.kb = knowledge_base_input 
        self.semua_aturan_penyakit = self.kb.dapatkan_semua_penyakit_dengan_aturannya()
        self.jumlah_total_aturan_di_db = self.kb.jumlah_total_aturan_di_db

    def forward_chaining_eksplisit(self, ids_gejala_pengguna):
        penyakit_kandidat_fc = []
        jejak_reasoning_fc = [] 

        if not ids_gejala_pengguna:
            jejak_reasoning_fc.append({"pesan": "Tidak ada gejala pengguna yang diberikan untuk Forward Chaining."})
            return [], jejak_reasoning_fc

        for id_penyakit, data_penyakit in self.semua_aturan_penyakit.items():
            gejala_pendefinisi_penyakit = data_penyakit['gejala_ids']
            total_gejala_pendefinisi = data_penyakit['total_gejala_pendefinisi']
            nama_penyakit_detail = self.kb.dapatkan_detail_penyakit(id_penyakit)
            nama_penyakit_str = nama_penyakit_detail['nama'] if nama_penyakit_detail else f"Penyakit ID {id_penyakit}"

            if not gejala_pendefinisi_penyakit or total_gejala_pendefinisi == 0:
                continue

            gejala_cocok_count = 0
            aturan_terpicu_untuk_penyakit_ini = []

            for id_gejala_user in ids_gejala_pengguna:
                if id_gejala_user in gejala_pendefinisi_penyakit:
                    gejala_cocok_count += 1
                    detail_gejala = self.kb.dapatkan_detail_gejala(id_gejala_user)
                    nama_gejala_str = detail_gejala['nama'] if detail_gejala else f"Gejala ID {id_gejala_user}"
                    
                    aturan_string = f"IF '{nama_gejala_str}' THEN '{nama_penyakit_str}'"
                    aturan_terpicu_untuk_penyakit_ini.append(aturan_string)
            
            persentase_kecocokan_gejala_penyakit = gejala_cocok_count / total_gejala_pendefinisi
            
            if persentase_kecocokan_gejala_penyakit >= FORWARD_CHAINING_THRESHOLD:
                penyakit_kandidat_fc.append({
                    'id_penyakit': id_penyakit,
                    'persentase_kecocokan_aturan': persentase_kecocokan_gejala_penyakit,
                    'jumlah_gejala_cocok': gejala_cocok_count,
                })
                jejak_reasoning_fc.append({
                    "penyakit": nama_penyakit_str,
                    "id_penyakit": id_penyakit,
                    "pesan": f"{nama_penyakit_str} dipertimbangkan karena {gejala_cocok_count} dari {total_gejala_pendefinisi} gejalanya ({persentase_kecocokan_gejala_penyakit*100:.2f}%) cocok dengan gejala pasien, melebihi threshold {FORWARD_CHAINING_THRESHOLD*100:.0f}%.",
                    "aturan_aktif": aturan_terpicu_untuk_penyakit_ini 
                })
        
        if not penyakit_kandidat_fc and not jejak_reasoning_fc: 
             jejak_reasoning_fc.append({"pesan": "Tidak ada penyakit yang memenuhi syarat Forward Chaining berdasarkan gejala yang diberikan."})

        return sorted(penyakit_kandidat_fc, key=lambda x: x['persentase_kecocokan_aturan'], reverse=True), jejak_reasoning_fc

    def hitung_probabilitas_naive_bayes_eksplisit(self, penyakit_kandidat_list, ids_gejala_pengguna):
        hasil_diagnosis_nb = []
        jejak_reasoning_nb = []

        if not penyakit_kandidat_list or not ids_gejala_pengguna:
            jejak_reasoning_nb.append({"penyakit": "N/A", "pesan": "Tidak ada kandidat penyakit atau gejala pengguna untuk Naive Bayes."})
            return [], jejak_reasoning_nb

        total_aturan_untuk_prior = self.jumlah_total_aturan_di_db if self.jumlah_total_aturan_di_db > 0 else 1 

        for kandidat in penyakit_kandidat_list:
            id_penyakit = kandidat['id_penyakit']
            data_penyakit_dari_kb = self.semua_aturan_penyakit.get(id_penyakit)
            detail_penyakit_obj = self.kb.dapatkan_detail_penyakit(id_penyakit)
            nama_penyakit_str = detail_penyakit_obj['nama'] if detail_penyakit_obj else f"Penyakit ID {id_penyakit}"
            
            reasoning_penyakit_ini = {
                "penyakit": nama_penyakit_str,
                "id_penyakit": id_penyakit,
                "langkah_perhitungan": []
            }

            if not data_penyakit_dari_kb:
                reasoning_penyakit_ini["langkah_perhitungan"].append("Data penyakit tidak ditemukan di Knowledge Base internal.")
                jejak_reasoning_nb.append(reasoning_penyakit_ini)
                continue

            jumlah_aturan_untuk_penyakit = data_penyakit_dari_kb.get('jumlah_aturan', 0)
            
            if jumlah_aturan_untuk_penyakit > 0 and total_aturan_untuk_prior > 0:
                prior_penyakit = jumlah_aturan_untuk_penyakit / total_aturan_untuk_prior
                reasoning_penyakit_ini["langkah_perhitungan"].append(
                    f"Prior P({nama_penyakit_str}) = (Jumlah Aturan Untuk Penyakit Ini) / (Total Aturan di KB) = {jumlah_aturan_untuk_penyakit} / {total_aturan_untuk_prior} = {prior_penyakit:.4f}"
                )
            else: 
                prior_penyakit = NAIVE_BAYES_LAPLACE_SMOOTHING 
                reasoning_penyakit_ini["langkah_perhitungan"].append(
                    f"Prior P({nama_penyakit_str}) (smoothed, karena tidak ada aturan spesifik atau total aturan nol) = {prior_penyakit:.4f}"
                )
            
            log_likelihood_total = 0.0
            list_likelihood_gejala_str = []

            gejala_pendefinisi_penyakit_set = set(data_penyakit_dari_kb['gejala_ids'])

            for id_gejala_user in ids_gejala_pengguna:
                detail_gejala_user = self.kb.dapatkan_detail_gejala(id_gejala_user)
                nama_gejala_user_str = detail_gejala_user['nama'] if detail_gejala_user else f"Gejala ID {id_gejala_user}"

                if id_gejala_user in gejala_pendefinisi_penyakit_set:
                    likelihood_gejala_individual = 1.0 
                else:
                    likelihood_gejala_individual = NAIVE_BAYES_LAPLACE_SMOOTHING 
                
                log_likelihood_total += math.log(likelihood_gejala_individual)
                list_likelihood_gejala_str.append(f"P('{nama_gejala_user_str}' | '{nama_penyakit_str}') = {likelihood_gejala_individual:.2f}")
            
            reasoning_penyakit_ini["langkah_perhitungan"].append(f"Likelihoods individual: {', '.join(list_likelihood_gejala_str)}")
            likelihood_produk = math.exp(log_likelihood_total)
            reasoning_penyakit_ini["langkah_perhitungan"].append(f"Produk Likelihood Π P(Gi | '{nama_penyakit_str}') = {likelihood_produk:.6f}")

            posterior_prob_unnormalized = prior_penyakit * likelihood_produk
            reasoning_penyakit_ini["langkah_perhitungan"].append(
                f"Posterior (unnormalized) P('{nama_penyakit_str}' | Gejala) ∝ Prior({prior_penyakit:.4f}) * Produk_Likelihood({likelihood_produk:.6f}) = {posterior_prob_unnormalized:.8f}"
            )
            
            hasil_diagnosis_nb.append({
                'id_penyakit': id_penyakit,
                'probabilitas_naive_bayes': posterior_prob_unnormalized, 
                'persentase_kecocokan_aturan': kandidat['persentase_kecocokan_aturan'] 
            })
            jejak_reasoning_nb.append(reasoning_penyakit_ini)
            
        return sorted(hasil_diagnosis_nb, key=lambda x: x['probabilitas_naive_bayes'], reverse=True), jejak_reasoning_nb

    def hitung_certainty_factor_eksplisit(self, hasil_naive_bayes_list, ids_gejala_pengguna):
        hasil_akhir_cf = []
        jejak_reasoning_cf = []

        if not hasil_naive_bayes_list or not ids_gejala_pengguna:
            jejak_reasoning_cf.append({"penyakit": "N/A", "pesan": "Tidak ada hasil Naive Bayes atau gejala pengguna untuk perhitungan CF."})
            return [], jejak_reasoning_cf

        for hasil_nb in hasil_naive_bayes_list:
            id_penyakit = hasil_nb['id_penyakit']
            
            data_penyakit_dari_kb = self.semua_aturan_penyakit.get(id_penyakit)
            detail_penyakit_obj = self.kb.dapatkan_detail_penyakit(id_penyakit)
            nama_penyakit_str = detail_penyakit_obj['nama'] if detail_penyakit_obj else f"Penyakit ID {id_penyakit}"

            reasoning_cf_penyakit_ini = {
                "penyakit": nama_penyakit_str,
                "id_penyakit": id_penyakit,
                "langkah_perhitungan_cf": []
            }

            if not data_penyakit_dari_kb or not data_penyakit_dari_kb.get('aturan_gejala'):
                reasoning_cf_penyakit_ini["langkah_perhitungan_cf"].append("Tidak ada data aturan gejala (MB/MD) di KB untuk penyakit ini. CF dihitung sebagai 0.")
                jejak_reasoning_cf.append(reasoning_cf_penyakit_ini)
                hasil_akhir_cf.append({ 
                    'id_penyakit': id_penyakit,
                    'probabilitas_naive_bayes': hasil_nb['probabilitas_naive_bayes'],
                    'certainty_factor': 0.0,
                    'persentase_kecocokan_aturan': hasil_nb['persentase_kecocokan_aturan']
                })
                continue
            
            aturan_gejala_penyakit = data_penyakit_dari_kb['aturan_gejala'] 
            cf_kombinasi_saat_ini = 0.0
            
            reasoning_cf_penyakit_ini["langkah_perhitungan_cf"].append(f"CF awal = {cf_kombinasi_saat_ini:.4f}")

            gejala_relevant_cf = [
                id_gejala_user for id_gejala_user in ids_gejala_pengguna 
                if id_gejala_user in aturan_gejala_penyakit and 
                   aturan_gejala_penyakit[id_gejala_user].get('mb') is not None
            ]
            
            if not gejala_relevant_cf:
                reasoning_cf_penyakit_ini["langkah_perhitungan_cf"].append("Tidak ada gejala relevan dari pasien yang memiliki nilai MB/MD untuk penyakit ini.")
                jejak_reasoning_cf.append(reasoning_cf_penyakit_ini)
                hasil_akhir_cf.append({
                    'id_penyakit': id_penyakit,
                    'probabilitas_naive_bayes': hasil_nb['probabilitas_naive_bayes'],
                    'certainty_factor': 0.0,
                    'persentase_kecocokan_aturan': hasil_nb['persentase_kecocokan_aturan']
                })
                continue

            gejala_relevant_cf.sort() 

            for id_gejala_user in gejala_relevant_cf:
                detail_gejala_user = self.kb.dapatkan_detail_gejala(id_gejala_user)
                nama_gejala_user_str = detail_gejala_user['nama'] if detail_gejala_user else f"Gejala ID {id_gejala_user}"

                mb_gejala = aturan_gejala_penyakit[id_gejala_user].get('mb', 0.0)
                md_gejala = aturan_gejala_penyakit[id_gejala_user].get('md', 0.0)
                cf_gejala_individual = mb_gejala - md_gejala 
                
                reasoning_cf_penyakit_ini["langkah_perhitungan_cf"].append(
                    f"Aturan: IF '{nama_gejala_user_str}' THEN '{nama_penyakit_str}' memberikan CF_gejala = MB({mb_gejala:.2f}) - MD({md_gejala:.2f}) = {cf_gejala_individual:.4f}"
                )

                cf_lama = cf_kombinasi_saat_ini
                cf_baru = cf_gejala_individual

                if cf_lama >= 0 and cf_baru >= 0:
                    cf_kombinasi_saat_ini = cf_lama + cf_baru * (1 - cf_lama)
                elif cf_lama < 0 and cf_baru < 0:
                    cf_kombinasi_saat_ini = cf_lama + cf_baru * (1 + cf_lama)
                else: 
                    denominator = (1 - min(abs(cf_lama), abs(cf_baru)))
                    if denominator == 0: 
                        cf_kombinasi_saat_ini = 1.0 if (cf_lama + cf_baru) > 0 else -1.0 
                    else:
                        cf_kombinasi_saat_ini = (cf_lama + cf_baru) / denominator
                
                reasoning_cf_penyakit_ini["langkah_perhitungan_cf"].append(
                    f"  Menggabungkan CF_kumulatif_lama({cf_lama:.4f}) dengan CF_gejala_individual({cf_baru:.4f}) -> CF_baru_kumulatif = {cf_kombinasi_saat_ini:.4f}"
                )
            
            skor_kepercayaan_cf = cf_kombinasi_saat_ini
            reasoning_cf_penyakit_ini["langkah_perhitungan_cf"].append(f"CF Total Final untuk {nama_penyakit_str} = {skor_kepercayaan_cf:.4f}")

            hasil_akhir_cf.append({
                'id_penyakit': id_penyakit,
                'probabilitas_naive_bayes': hasil_nb['probabilitas_naive_bayes'], 
                'certainty_factor': skor_kepercayaan_cf,
                'persentase_kecocokan_aturan': hasil_nb['persentase_kecocokan_aturan'] 
            })
            jejak_reasoning_cf.append(reasoning_cf_penyakit_ini)

        return sorted(hasil_akhir_cf, key=lambda x: x['certainty_factor'], reverse=True), jejak_reasoning_cf