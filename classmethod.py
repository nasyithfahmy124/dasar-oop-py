class tokogacor:
    def __init__(self,produk,harga):
        self.barang = produk
        self.harga = harga
    def info(self):
        return f'produk {self.barang},harga {self.harga}'
    
    @staticmethod
    def hitung_diskon(harga,persen):
        return harga - (harga * persen / 100)
p1 = tokogacor('es cream',30000)
p2 = tokogacor('esteh',40000)

print(p1.info())
print(p2.info())

print('harga eskrim setelah didiskonadlah',p1.hitung_diskon(p1.harga,10))
print('---'*30)

class buku:
    def __init__(self,judul,penulis,tahun):
        self.judul = judul
        self.pengarang = penulis
        self.tahun = tahun
    def info(self):
        return f"'{self.judul}' oleh {self.pengarang} ({self.tahun})"
    @staticmethod
    def pengembalian(hari_pinjam,hari_balik):
        if hari_pinjam > hari_balik:
            return f'sisa pinjam masih {hari_pinjam - hari_balik} hari'
        else:
            return f'sudah kadaluarsa'
a1 = buku('laskar','ahmad',2021)
print(a1.info())
print(a1.pengembalian(21,12))