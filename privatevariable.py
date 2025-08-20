class data_siswa:
    def __init__(self,nama,nilai):
        self.nama = nama 
        self.__nilai = nilai
    def lihat_nilai(self,hasil):
         if 0 <= hasil <= 100:
            self.__nilai = hasil
            return f'{self.nama} berhasil di ubah menjadi {self.__nilai}'
         else:
             print('nilai tifak di anatra 1000')

data1 = data_siswa('kiww',90)
print(data1.__dict__)
print(data1.lihat_nilai(900))


print('---'*10)
class akunbank:
    def __init__(self,nama,saldo):
        self.pemilik = nama
        self.__saldo = saldo
    def tambah_saldo(self,tambah):
        if self.__saldo > 0:
            self.__saldo += tambah
            return f'ini saldo setelah di tambah {tambah},ini total saldo = {self.__saldo}'
    def kurang_saldo(self,kurang):
        self.__saldo -= kurang
        return f'ini saldo setelah di kurangi {kurang},ini total saldo = {self.__saldo}'
a1 = akunbank('ubed',10000)
print(a1.tambah_saldo(90))
print(a1.kurang_saldo(90))

print('---'*30)
class tabungan:
    def __init__(self,nama,tabungan):
        self.nama = nama
        self.__uang = tabungan
    def cek_saldo(self):
        return self.__uang
    def tambah(self,jumlah):
        if jumlah > 0:
            self.__uang += jumlah
            return f'saldo pemilik {self.nama} setelah di tambah {jumlah} = {self.__uang}'
        else:
            print('eeror gess')
    def kurang(self,kurang):
        if kurang < self.__uang:
            self.__uang -= kurang
            return f'ini saldo setelah di kurangi {kurang} = {self.__uang}'
        else:
            print('saldo tdk cukup')
siswa1 = tabungan('anjas',5000)
print(siswa1.tambah(2000))
print(siswa1.kurang(1000))
print(siswa1.kurang(10000))

class gajikaryawan:
    def __init__(self,pemilik,gaji):
        self.nama = pemilik
        self.__bayaran = gaji
    def cek_gaji(self):
        return self.__bayaran
    def ubahgaji(self,nilai):
        if nilai >= 3000000:
            self.__bayaran = nilai
            return f'haji pak {self.nama} di ubah menjadi {self.__bayaran}'
        else:
            print('eror ges')
k1 = gajikaryawan('dipta',3500000)
print(k1.ubahgaji(700000))


print('--'*30)
class kasir:
    def __init__(self,nama,harga,stok):
        self.barang = nama
        self.__harga = harga
        self.__stok = stok
    def set_harga(self,nilai):
        if nilai > 0:
            self.__harga = nilai
            return f'harga udah di ubah menjadi {nilai}'
        else:
            return 'eror wkwk'
    def tambah_stok(self,jumlah):
        if jumlah > 0:
            self.__stok += jumlah
            return f'ini total stok barang {self.__stok}'
        else:
            return 'eror gess'
    def kurang_stok(self,banyak):
        if banyak <= self.__stok:
            self.__stok -= banyak
            return f'hasil stok setelah dikurangi {self.__stok}'
        else:
            return 'eror gess raiso di kurangi'
b1 = kasir('eskrim',90000,12)
print('ini data barangnya',b1.__dict__)
print(b1.tambah_stok(8))
print(b1.kurang_stok(20))

#statismetod
@staticmethod
class claculator:
    def tambah(a,b):
        return a + b
print(claculator.tambah(0,3))

#manual
class kalkulator:
    def __init__(self,a,b):
        self.angka1 = a
        self.angka2 = b
    def jumlah(self):
        return self.angka1 +self.angka2
a1 = kalkulator(9,1)
print(a1.jumlah())