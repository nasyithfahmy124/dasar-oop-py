class infoBuku:
    def __init__(self,judul,penulis):
        self.judul = judul
        self.pengarang = penulis
    def info(self):
        print(f'ini hasil buku judul : {self.judul} , penulis {self.pengarang}')
buku1 = infoBuku('anjay','dipta')
buku1.info()

class persegiPanjang:
    def __init__(self,panjang,lebar):
        self.panjang = panjang
        self.lebar = lebar
    def luas(self):
        luas = self.panjang * self.lebar
        print(f'ini hasil perhitungan luasnya denga panjang {self.panjang} dan lebar {self.lebar} : {luas}')
    def keliling(self):
        kel = 2 * (self.panjang + self.lebar)
        print(f'ini hasilnya = {kel}')
per1 = persegiPanjang(1,3)
per1.luas()
per1.keliling()

class akunbank:
    def __init__(self,nama,saldo):
        self.pemilik = nama
        self.saldo = saldo
    def deposit(self,jumlah):
        self.saldo += jumlah
        print(self.saldo)
    def tarik(self,kurang):
        if self.saldo < kurang:
            print(f'saldo masih kurang')
        else:
            self.saldo -= kurang
            print(self.saldo)
akun1 = akunbank('ubed',9000)
print(akun1.tarik(1000))

class Infomobil:
    def __init__(self,merk,kecepatan_awal = 0):
        self.tipe = merk
        self.laju = kecepatan_awal
    def jalan(self,naik):
        self.laju += naik
    def rem(self,turun):
        self.laju -= turun
    def info(self):
        print(f'ini info kecepatan mobil saat ini = {self.laju}')
a = Infomobil('beat',90)
a.jalan(1000)
a.rem(89)
a.info()