class kendaran:
    def __init__(self,merk,kecepatan):
        self.nama = merk
        self.cepet = kecepatan
ken1 = kendaran('beat',90)
ken2 = kendaran('vario',10)
print(ken1.__dict__)
print(ken2.__dict__)

print('----'*20)
print('soal 2')

class pegawai:
    def __init__(self,nama,saldo):
        self.pemilik = nama
        self.saldo = saldo
    def penarikan(self,jumlah):
        self.saldo += jumlah
k = pegawai('ubed',90000)
print(f'ini saldo awal {k.pemilik} = {k.saldo}')
k.penarikan(10000)
print(f'ini saldo penambaham {k.saldo}')

class karwan:
    def __init__(self,nama,gaji):
        self.pemilik = nama
        self.gaji = gaji
    def kenaikan(self,persen):
        kenaikan = self.gaji + (persen / 100)
        self.gaji += kenaikan
data1 = karwan('ubed',192)
print(data1.__dict__)   
data1.kenaikan(10)
print('ini data kenaikannya:',data1.gaji)

class film:
    def __init__(self,nama,tahun,rate):
        self.nama = nama
        self.rilis = tahun
        self.rate   = rate
    def update(self,ratingup):
        self.rating = ratingup
film1 = film('kiw',22,100)
print('ini data sebelum di update',film1.__dict__)
film1.update(8.9)
print(f'ini data sesudah di update{film1.rating}')

class pegawai:
    def __init__(self,nama,saldo):
        self.pemilik = nama
        self.saldo = saldo
    def penarikan(self,jumlah):
        self.saldo += jumlah
    def pengurangan(self,kurang):
        if self.saldo < 0:
            print('saldo tidak bisa di kurangi')
        else:
            self.saldo -= kurang
k = pegawai('ubed',0)
print(f'ini saldo awal {k.pemilik} = {k.saldo}')
k.penarikan(0)
print(f'ini saldo penambaham {k.saldo}')
k.pengurangan(10)
print(f'ini saldo setelah di kurangi{k.saldo}')

class hewanPeliharaan:
    def __init__(self,nama,jenis,energi=100):
        self.hewan = nama
        self.jenis = jenis
        self.energi = energi
    def berimakan(self,jumlah):
        self.energi += jumlah
    def ajakmain(self,jumlah):
        self.energi -= jumlah
hewan1 = hewanPeliharaan('anjing','hewan')
print(f'ini awalan = {hewan1.__dict__}')
hewan1.ajakmain(10)
print(hewan1.energi)

class restok :
    def __init__(self,harga,nama):
        self.nama = nama
        self.harga = harga
    def menambah(self,jumlah):
        pass

print('----'*20)
print('soal tgl 9')
print('----'*20)

class penulis:
    def  __init__(self,nama,judul,tahun):
        self.pemilik = nama
        self.judul = judul
        self.tahun = tahun
buku1 = penulis('laskar pelangi','kiww',2022)
print(buku1.__dict__)

# class data_mahasiswa:
#     def __init__(self,nama,nim,jurusan):
#         self.nama = nama
#         self.nim = nim
#         self.jurusan = jurusan
# siswa = input('masukan nama:')
# nim = int(input('masukan nim mahasiswa:'))
# jurusan = input('masukan jurusan:')

# a = data_mahasiswa(siswa,nim,jurusan)
# print(a.__dict__)

class luas_segitiga:
    def __init__(self,panjang,lebar):
        self.panjang = panjang
        self.lebar = lebar
    def luas(self):
        hasil = self.lebar * self.panjang
        return hasil
a = luas_segitiga(10,9)
print(a.luas())