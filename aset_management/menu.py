from .daftar_aset import DaftarAset
from .class_aset import Aset
class Menu():
    def __init__(self):
        self.daftar_aset = DaftarAset()

    def menu_daftar_aset(self):
        while True:
            print("== Daftar seluruh aset ==")
            print("0. kembali")
            print("1. Daftar aset mobil")
            print("2. Daftar aset motor")
            print("3. Daftar aset rumah")
            print("4. Daftar aset toko")
            print("5. Daftar semua aset")
    
            pilih = input("Pilih angka menu: ").strip().lower()
            if pilih not in ("0", "1", "2", "3", "4", "5"):
                print("Pilih angka 0-5")
                continue
            elif pilih == "1":
                list = self.daftar_aset.list_mobil
                print("Tampilkan aset mobil: ")
                if len(list) < 1:
                    print("Aset mobil sedang kosong\n")
                else:
                    for i, mobil in enumerate(list):
                        print(f"\nMobil {i+1}")
                        for atribut, nilai in vars(mobil).items():
                            print(f"{atribut}: {nilai}")
            elif pilih == "2":
                list = self.daftar_aset.list_motor
                print("Tampilkan aset motor: ")
                if len(list) < 1:
                    print("Aset motor sedang kosong\n")
                else:
                    for i, motor in enumerate(list):
                        print(f"\nMotor {i+1}")
                        for atribut, nilai in vars(motor).items():
                            print(f"{atribut}: {nilai}")
            elif pilih == "3":
                list = self.daftar_aset.list_rumah
                print("Tampilkan aset rumah: ")
                if len(list) < 1:
                    print("Aset rumah sedang kosong\n")
                else:
                    for i, rumah in enumerate(list):
                        print(f"\nRumah {i+1}")
                        for atribut, nilai in vars(rumah).items():
                            print(f"{atribut}: {nilai}")
            elif pilih == "4":
                list = self.daftar_aset.list_toko
                print("Tampilkan aset toko: ")
                if len(list) < 1:
                    print("Aset toko sedang kosong\n")
                else:
                    for i, toko in enumerate(list):
                        print(f"\nToko {i+1}")
                        for atribut, nilai in vars(toko).items():
                            print(f"{atribut}: {nilai}")
            elif pilih == "5":
                list = self.daftar_aset.list_all_aset()
                print("Tampilkan semua aset: ")
                if len(list) < 1:
                    print("Semua aset sedang kosong\n")
                else:
                    for i, aset in enumerate(list):
                        if isinstance(aset, Aset):
                            print(f"{i+1}. {aset.info()}")
            elif pilih == "0":
                break

    def menu_tambah_aset(self):
        while True:
            print("== Penambahan aset ==")
            print("0. kembali")
            print("1. Tambah aset mobil")
            print("2. Tambah aset motor")
            print("3. Tambah aset rumah")
            print("4. Tambah aset toko")
    
            pilih = input("Pilih angka menu: ").strip().lower()
            if pilih not in ("0", "1", "2", "3", "4"):
                print("Pilih angka 0-4")
                continue
            elif pilih == "1":
                print("Tambah aset mobil")
                print("Masukkan kode aset dengan awalan \"mbl####\"")
                self.daftar_aset.tambah_aset()
            elif pilih == "2":
                print("Tambah aset motor")
                print("Masukkan kode aset dengan awalan \"mtr####\"")
                self.daftar_aset.tambah_aset()
            elif pilih == "3":
                print("Tambah aset rumah")
                print("Masukkan kode aset dengan awalan \"rmh####\"")
                self.daftar_aset.tambah_aset()
            elif pilih == "4":
                print("Tambah aset toko")
                print("Masukkan kode aset dengan awalan \"tko####\"")
                self.daftar_aset.tambah_aset()
            elif pilih == "0":
                break
    
    def menu_hapus_aset(self):
        while True:
            print("== Penghapusan Aset ==")
            print("0. kembali")
            print("1. Hapus aset mobil")
            print("2. Hapus aset motor")
            print("3. Hapus aset rumah")
            print("4. Hapus aset toko")
    
            pilih = input("Pilih angka menu: ").strip().lower()
            if pilih not in ("0", "1", "2", "3", "4"):
                print("Pilih angka 0-4")
                continue
            elif pilih == "1":
                print("Masukkan kode aset dengan awalan \"mbl####\"")
                kode = input("Masukkan kode aset yang ingin anda hapus: ").strip()
                if self.daftar_aset.hapus_aset(kode):
                    print(f"Berhasil menghapus aset mobil {kode}")
                else:
                    print(f"Aset {kode} tidak berhasil ditemukan")
            elif pilih == "2":
                print("Masukkan kode aset dengan awalan \"mtr####\"")
                kode = input("Masukkan kode aset yang ingin anda hapus: ").strip()
                if self.daftar_aset.hapus_aset(kode):
                    print(f"Berhasil menghapus aset motor {kode}")
                else:
                    print(f"Aset {kode} tidak berhasil ditemukan")
            elif pilih == "3":
                print("Masukkan kode aset dengan awalan \"rmh####\"")
                kode = input("Masukkan kode aset yang ingin anda hapus: ").strip()
                if self.daftar_aset.hapus_aset(kode):
                    print(f"Berhasil menghapus aset rumah {kode}")
                else:
                    print(f"Aset {kode} tidak berhasil ditemukan")
            elif pilih == "4":
                print("Masukkan kode aset dengan awalan \"tko####\"")
                kode = input("Masukkan kode aset yang ingin anda hapus: ").strip()
                if self.daftar_aset.hapus_aset(kode):
                    print(f"Berhasil menghapus aset toko {kode}")
                else:
                    print(f"Aset {kode} tidak berhasil ditemukan")
            elif pilih == "0":
                break
    
    def menu_cari_aset(self):
        while True:
            print("== Pencarian aset ==")
            print("0. kembali")
            print("1. Cari aset")
    
            pilih = input("Pilih angka menu: ").strip().lower()
            if pilih not in ("0", "1"):
                print("Pilih angka 0-1")
                continue
            elif pilih == "1":
                kriteria = input("Masukkan kriteria pencarian aset: ").strip()
                hasil = self.daftar_aset.cari_aset(kriteria)
                if len(hasil) < 1:
                    print("Pencarian tidak menemukan sesuatu")
                else:
                    for i, pencarian in enumerate(hasil):
                        if isinstance(pencarian, Aset):
                            print(f"{i+1}. {pencarian.info()}")
            elif pilih == "0":
                break

    def menu_ubah_aset(self):
        while True:
            print("== Pembaruan aset ==")
            print("0. kembali")
            print("1. Perbarui aset mobil")
            print("2. Perbarui aset motor")
            print("3. Perbarui aset rumah")
            print("4. Perbarui aset toko")
    
            pilih = input("Pilih angka menu: ").strip().lower()
            if pilih not in ("0", "1", "2", "3", "4"):
                print("Pilih angka 0-4")
                continue
            elif pilih == "1":
                print("Masukkan kode aset dengan awalan \"mbl####\"")
                kode = input("Masukkan kode aset yang ingin anda perbarui: ").strip()
                print("Masukkan atribut yang ingin anda perbarui")
                attr = input("Atribut: ").strip().lower()
                self.daftar_aset.ubah_aset(kode, attr)
            elif pilih == "2":
                print("Masukkan kode aset dengan awalan \"mtr####\"")
                kode = input("Masukkan kode aset yang ingin anda perbarui: ").strip()
                print("Masukkan atribut yang ingin anda perbarui")
                attr = input("Atribut: ").strip().lower()
                self.daftar_aset.ubah_aset(kode, attr)
            elif pilih == "3":
                print("Masukkan kode aset dengan awalan \"rmh####\"")
                kode = input("Masukkan kode aset yang ingin anda perbarui: ").strip()
                print("Masukkan atribut yang ingin anda perbarui")
                attr = input("Atribut: ").strip().lower()
                self.daftar_aset.ubah_aset(kode, attr)
            elif pilih == "4":
                print("Masukkan kode aset dengan awalan \"tko####\"")
                kode = input("Masukkan kode aset yang ingin anda perbarui: ").strip()
                print("Masukkan atribut yang ingin anda perbarui")
                attr = input("Atribut: ").strip().lower()
                self.daftar_aset.ubah_aset(kode, attr)
            elif pilih == "0":
                break
    
    def menu_utama(self):
        print("=== Aset management project ===")
        while True:
            print("== Menu utama ==")
            print("0. Keluar")
            print("1. Lihat daftar aset yang dimiliki")
            print("2. Tambah aset")
            print("3. Hapus aset")
            print("4. Perbarui aset")
            print("5. Cari aset")

            pilih = input("Pilih angka menu: ").strip().lower()
            if pilih not in ("0", "1", "2", "3", "4", "5"):
                print("Pilih angka 0-5")
                continue
            elif pilih == "1":
                self.menu_daftar_aset()
            elif pilih == "2":
                self.menu_tambah_aset()
            elif pilih == "3":
                self.menu_hapus_aset()
            elif pilih == "4":
                self.menu_ubah_aset()
            elif pilih == "5":
                self.menu_cari_aset()
            elif pilih == "0":
                break
