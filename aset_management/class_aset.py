from abc import ABC, abstractmethod

class Aset(ABC):
    def __init__(self, kode, nama, harga, tanggal_beli, lokasi):
        self.kode = kode
        self.nama = nama
        self.harga = harga
        self.tanggal_beli = tanggal_beli
        self.lokasi = lokasi

    @abstractmethod
    def info(self):
        pass
    
    def ubah_atribut(self, attr):
        nilai = input(f"Ubah {attr} menjadi: ")
        setattr(self, attr, nilai)
        print(f"{attr} berhasil diubah menjadi {nilai}")
    def hapus_atribut(self, attr):
        print(f"{attr} dihapus")
        setattr(self, attr, "")

class Mobil(Aset):
    def __init__(self, kode, nama, model, harga, tanggal_beli, tahun_produksi="2000", lokasi="", transmisi="", bahan_bakar=""):
        super().__init__(kode, nama, harga, tanggal_beli, lokasi)
        self.model = model
        self.tahun_produksi = tahun_produksi
        self.transmisi = transmisi
        self.bahan_bakar = bahan_bakar

    def info(self):
        data = {
            "kode": self.kode,
            "nama": self.nama,
            "model": self.model,
            "harga": self.harga,
            "tanggal_beli": self.tanggal_beli,
            "lokasi": self.lokasi,
            "tahun_produksi": self.tahun_produksi,
            "transmisi": self.transmisi,
            "bahan_bakar": self.bahan_bakar
        }
        return data
    
    def nyalakan(self):
        print(f"Mesin mobil {self.nama} {self.model} keluaran {self.tahun_produksi} dinyalakan... broom.. broom..")
        
    def matikan(self):
        print(f"Mesin mobil {self.nama} {self.model} keluaran {self.tahun_produksi} dimatikan")

class Motor(Aset):
    def __init__(self, kode, nama, model, harga, tanggal_beli, tahun_produksi="2000", lokasi="", transmisi="", bahan_bakar=""):
        super().__init__(kode, nama, harga, tanggal_beli, lokasi)
        self.model = model
        self.tahun_produksi = tahun_produksi
        self.transmisi = transmisi
        self.bahan_bakar = bahan_bakar
        
    def info(self):
        data = {
            "kode": self.kode,
            "nama": self.nama,
            "model": self.model,
            "harga": self.harga,
            "tanggal_beli": self.tanggal_beli,
            "lokasi": self.lokasi,
            "tahun_produksi": self.tahun_produksi,
            "transmisi": self.transmisi,
            "bahan_bakar": self.bahan_bakar
        }
        return data
    

    def nyalakan(self):
        print(f"Mesin motor {self.nama} {self.model} keluaran {self.tahun_produksi} dinyalakan... broom.. broom..")
        
    def matikan(self):
        print(f"Mesin motor {self.nama} {self.model} keluaran {self.tahun_produksi} dimatikan")

class Rumah(Aset):
    def __init__(self, kode, nama, harga, tanggal_beli, lokasi, luas_tanah="0", tingkat_lantai="1", total_kamar="1", total_kamar_mandi="1"):
        super().__init__(kode, nama, harga, tanggal_beli, lokasi)
        self.tingkat_lantai = tingkat_lantai
        self.luas_tanah = luas_tanah
        self.total_kamar = total_kamar
        self.total_kamar_mandi = total_kamar_mandi

    def info(self):
        data = {
            "kode": self.kode,
            "nama": self.nama,
            "harga": self.harga,
            "tanggal_beli": self.tanggal_beli,
            "lokasi": self.lokasi,
            "luas_tanah": self.luas_tanah,
            "tingkat_lantai": self.tingkat_lantai,
            "total_kamar": self.total_kamar,
            "total_kamar_mandi": self.total_kamar_mandi
        }
        return data
    

    def buka(self):
        print(f"Rumah {self.nama} di{self.lokasi} dengan luas {self.luas_tanah} dibuka")
        
    def kunci(self):
        print(f"Rumah {self.nama} di{self.lokasi} dengan luas {self.luas_tanah} dikunci")

class Toko(Aset):
    def __init__(self, kode, nama, harga, tanggal_beli, lokasi, luas_tanah="0", tingkat_lantai="1", total_kamar="1", total_kamar_mandi="1"):
        super().__init__(kode, nama, harga, tanggal_beli, lokasi)
        self.tingkat_lantai = tingkat_lantai
        self.luas_tanah = luas_tanah
        self.total_kamar = total_kamar
        self.total_kamar_mandi = total_kamar_mandi
    
    def info(self):
        data = {
            "kode": self.kode,
            "nama": self.nama,
            "harga": self.harga,
            "tanggal_beli": self.tanggal_beli,
            "lokasi": self.lokasi,
            "luas_tanah": self.luas_tanah,
            "tingkat_lantai": self.tingkat_lantai,
            "total_kamar": self.total_kamar,
            "total_kamar_mandi": self.total_kamar_mandi
        }
        return data

    def buka(self):
        print(f"Rumah {self.nama} di{self.lokasi} dengan luas {self.luas_tanah} dibuka")
        
    def kunci(self):
        print(f"Rumah {self.nama} di{self.lokasi} dengan luas {self.luas_tanah} dikunci")
