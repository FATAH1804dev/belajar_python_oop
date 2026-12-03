import json
import os
import random


class PembacaSoalUjian:
    def __init__(self, base_dir=None):
        self.base_dir = base_dir or os.path.dirname(os.path.abspath(__file__))
        self.direktori_paket = os.path.join(self.base_dir, "paket_soal")

    def ambil_paket_soal(self, paket):
        path_file = os.path.join(
            self.direktori_paket, f"paket_soal{paket}.json"
        )
        with open(path_file, "r") as file:
            data_ujian = json.load(file)

        for soal in data_ujian:
            soal["paket"] = paket
        return data_ujian

    def pilih_paket_soal(self, total_paket):
        paket_soal_random = random.randint(1, total_paket)

        print("1. Pilih paket soal ujian langsung")
        print("2. Pilih paket soal ujian acak")
        while True:
            pilihan = input("Pilih 1/2? ").strip()
            if pilihan == "1":
                while True:
                    print(f"Pilih paket soal antara 1-{total_paket}")
                    try:
                        pilih_paket = int(input("Pilih paket anda? "))
                        if pilih_paket > total_paket:
                            continue
                        data_paket_soal = self.ambil_paket_soal(pilih_paket)
                    except ValueError:
                        print("Masukkan input yang valid")
                        continue
                    except FileNotFoundError:
                        print("Pake soal yang dipilih tidak ditemukan")
                        continue
                    break
            elif pilihan == "2":
                data_paket_soal = self.ambil_paket_soal(paket_soal_random)
            else:
                continue
            break
        return data_paket_soal

    def baca_paket_soal(self, data_ujian, nomor):
        opsi = ("a", "b", "c", "d")
        print(f"\n{nomor + 1}. {data_ujian['soal']}")
        for indeks, jawaban in enumerate(data_ujian["jawaban"]):
            print(f"\t{opsi[indeks].upper()}. {jawaban}")
