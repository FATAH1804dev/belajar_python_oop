from .class_aset import Aset, Mobil, Motor, Rumah, Toko


class DaftarAset():
    def __init__(self):
        self.list_mobil = []
        self.list_motor = []
        self.list_rumah = []
        self.list_toko = []
        self.kode_list = ("mbl", "mtr", "rmh", "tko")

    def cek_kode(self, kode):
        if kode[:3] == self.kode_list[0]:
            for mobil in self.list_mobil:
                if mobil.kode == kode:
                    return True
                else:
                    continue
            return False
        elif kode[:3] == self.kode_list[1]:
            for motor in self.list_motor:
                if motor.kode == kode:
                    return True
                else:
                    continue
            return False
        elif kode[:3] == self.kode_list[2]:
            for rumah in self.list_rumah:
                if rumah.kode == kode:
                    return True
                else:
                    continue
            return False
        elif kode[:3] == self.kode_list[3]:
            for toko in self.list_toko:
                if toko.kode == kode:
                    return True
                else:
                    continue
            return False
        else:
            print("Kode yang anda masukkan tidak valid")
            return False

    def ambil_aset(self, kode):
        valid_kode = self.cek_kode(kode)
        if valid_kode:
            if kode[:3] == self.kode_list[0]:
                for mobil in self.list_mobil:
                    if mobil.kode == kode:
                        return mobil
                    else:
                        continue
            elif kode[:3] == self.kode_list[1]:
                for motor in self.list_motor:
                    if motor.kode == kode:
                        return motor
                    else:
                        continue
            elif kode[:3] == self.kode_list[2]:
                for rumah in self.list_rumah:
                    if rumah.kode == kode:
                        return rumah
                    else:
                        continue
            elif kode[:3] == self.kode_list[3]:
                for toko in self.list_toko:
                    if toko.kode == kode:
                        return toko
                    else:
                        continue
        else:
            return False


    def hapus_aset(self, kode):
        valid_kode = self.cek_kode(kode)
        if valid_kode:
            if kode[:3] == self.kode_list[0]:
                for i, mobil in enumerate(self.list_mobil):
                    if mobil.kode == kode:
                        del self.list_mobil[i]
                        return True
                    else:
                        continue
                return False
            elif kode[:3] == self.kode_list[1]:
                for i, motor in enumerate(self.list_motor):
                    if motor.kode == kode:
                        del self.list_motor[i]
                        return True
                    else:
                        continue
                return False
            elif kode[:3] == self.kode_list[2]:
                for i, rumah in enumerate(self.list_rumah):
                    if rumah.kode == kode:
                        del self.list_rumah[i]
                        return True
                    else:
                        continue
                return False
            elif kode[:3] == self.kode_list[3]:
                for i, toko in enumerate(self.list_toko):
                    if toko.kode == kode:
                        del self.list_toko[i]
                        return True
                    else:
                        continue
                return False
        else:
            return False

    def tambah_aset(self):
        
        while True:
            kode = input("Masukkan kode aset: ").strip().lower()
            if not kode.startswith(self.kode_list):
                print("Masukkan kode yang valid ")
                continue
            else:
                if self.cek_kode(kode):
                    print("Kode telah terdafar")
                    continue
                else:
                    break
                
        nama = input("Masukkan nama aset: ").strip().lower()
        harga = input("Masukkan harga aset: ").strip().lower()
        tanggal_beli = input("Masukkan tanggal pembelian aset: ").strip().lower()

        if kode[:3] == self.kode_list[0]:
            model = input("Masukkan model aset: ").strip().lower()
            mobil = Mobil(kode, nama, model, harga, tanggal_beli)
            self.list_mobil.append(mobil)
        elif kode[:3] == self.kode_list[1]:
            model = input("Masukkan model aset: ").strip().lower()
            motor = Motor(kode, nama, model, harga, tanggal_beli)
            self.list_motor.append(motor)
        elif kode[:3] == self.kode_list[2]:
            lokasi = input("Masukkan lokasi aset: ").strip().lower()
            rumah = Rumah(kode, nama, harga, tanggal_beli, lokasi)
            self.list_rumah.append(rumah)
        elif kode[:3] == self.kode_list[3]:
            lokasi = input("Masukkan lokasi aset: ").strip().lower()
            toko = Toko(kode, nama, harga, tanggal_beli, lokasi)
            self.list_toko.append(toko)
        else:
            print("Input kode invalid")
            raise SystemExit(1)

    def list_all_aset(self):
        list = []
        for mobil in self.list_mobil:
            list.append(mobil)
        for motor in self.list_motor:
            list.append(motor)
        for rumah in self.list_rumah:
            list.append(rumah)
        for toko in self.list_toko:
            list.append(toko)
        return list

    def ubah_aset(self, kode, attr):
        valid_aset = self.ambil_aset(kode)
        if valid_aset is False:
            print(f"Aset {kode} tidak ditemukan")
            return
        if not isinstance(valid_aset, Aset):
            print(f"Aset {kode} bukan turunan aset")
            return
        if attr not in vars(valid_aset):
            print(f"Atribut {attr} tidak tersedia")
            return
        valid_aset.ubah_atribut(attr)
        print(f"Atribut {attr} pada aset {type(valid_aset).__name__.lower()} telah diperbarui")
            

    def cari_aset(self, cari):
        list_aset_dicari = []
        if isinstance(cari, str):
            cari = cari.strip().casefold()
        for aset in self.list_all_aset():
            for atribut, nilai in vars(aset).items():
                if isinstance(nilai, str):
                    nilai = nilai.casefold()
                    if  cari in nilai:
                        list_aset_dicari.append(aset)
                        break

        return list_aset_dicari