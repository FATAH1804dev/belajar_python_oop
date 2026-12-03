from .read_soal_ujian import PembacaSoalUjian
from .write_soal_ujian import PenulisSoalUjian


class Ujian:
    def __init__(self, data_ujian, pembaca_soal):
        self.data_ujian = data_ujian
        self.pembaca_soal = pembaca_soal
        self.soal_benar = 0
        self.soal_salah = 0

    def _minta_jawaban(self, jawaban):
        pilihan = ("a", "b", "c", "d")
        while True:
            jawaban_user = input("A/B/C/D? ").strip().lower()
            if jawaban_user in pilihan:
                return jawaban[pilihan.index(jawaban_user)]

    def _tampilkan_hasil(self):
        total_soal = self.soal_benar + self.soal_salah
        if total_soal == 0:
            print("Error: Tidak ada soal untuk dihitung.")
            return

        nilai = self.soal_benar / total_soal * 100
        print("Total benar:", self.soal_benar)
        print("Total salah:", self.soal_salah)
        print(f"Hasil Ujian: {nilai:.2f}")

    def mulai(self):
        for nomor, soal in enumerate(self.data_ujian):
            self.pembaca_soal.baca_paket_soal(soal, nomor)
            jawaban_user = self._minta_jawaban(soal["jawaban"])
            if jawaban_user == soal["jawaban_benar"]:
                self.soal_benar += 1
            else:
                self.soal_salah += 1

        self._tampilkan_hasil()
        print("\nKerjakan soal ujian lagi? (y/n) ")


class AplikasiUjianSekolah:
    def __init__(self, total_paket=10):
        self.total_paket = total_paket
        self.pembaca_soal = PembacaSoalUjian()
        self.penulis_soal = PenulisSoalUjian()

    def _tanya_lanjut(self):
        while True:
            lanjut = input("Lanjut? ").strip().lower()
            if lanjut in ("y", "n"):
                return lanjut
            print("(y/n?)")

    def mulai(self):
        self.penulis_soal.buat_paket_soal(self.total_paket)

        while True:
            print("=== Ujian Sekolah ===")
            data_ujian = self.pembaca_soal.pilih_paket_soal(self.total_paket)
            if not data_ujian:
                print("Error: Paket soal kosong.")
                raise SystemExit(1)

            print(f"== Anda mendapatkan paket soal {data_ujian[0]['paket']} ==")
            print("== Mulai Kerjakan ==")
            Ujian(data_ujian, self.pembaca_soal).mulai()

            if self._tanya_lanjut() == "n":
                break

        print("== Ujian Berakhir ==")
        print("=== Ujian Sekolah ===")
