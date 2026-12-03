import json
import os
import random


class PenulisSoalUjian:
    def __init__(self, base_dir=None):
        self.base_dir = base_dir or os.path.dirname(os.path.abspath(__file__))

    def ambil_soal(self):
        path_bank_soal = os.path.join(self.base_dir, "bank_soal.txt")
        with open(path_bank_soal, "r") as file:
            return [baris.strip() for baris in file]

    def buat_soal(self):
        data_ujian = []
        for baris in self.ambil_soal():
            soal, daftar_jawaban = baris.split("|")
            jawaban = daftar_jawaban.split(",")
            jawaban_benar = jawaban[0]
            random.shuffle(jawaban)
            data_ujian.append(
                {
                    "soal": soal,
                    "jawaban": jawaban,
                    "jawaban_benar": jawaban_benar,
                }
            )

        random.shuffle(data_ujian)
        return data_ujian

    def buat_paket_soal(self, total_paket_soal):
        path_paket_soal = os.path.join(self.base_dir, "paket_soal")
        os.makedirs(path_paket_soal, exist_ok=True)

        for nomor in range(1, total_paket_soal + 1):
            path_file = os.path.join(
                path_paket_soal, f"paket_soal{nomor}.json"
            )
            with open(path_file, "w") as file:
                json.dump(self.buat_soal(), file, indent=4)
