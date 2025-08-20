# class hero:
#     pass


# hero1 = hero() #object
# hero2 = hero()

# hero1.name = 'ubed'
# hero1.nyawa = 200

# hero2.name = 'kww'
# hero2.nyawa = 900

# print(hero1.__dict__)
# print(hero2.name) #memanggil nama

class hero :
    def __init__(self,name,nyawa):
        self.name = name
        self.nyawa = nyawa
hero1 = hero('ubed',200)
for key,value in hero1.__dict__.items():
    print(f'{key} : {value}')
print(hero1.__dict__)

class buku:
    def __init__(self,buku,harga):
        self.buku = buku
        self.harga = harga
buku1 = buku('sam pitak',90000)
buku2 = buku('turno lele',91000)
print(buku1.__dict__)

class akunBRi:
    def __init__(self,pemilik,saldo):
        self.nama = pemilik
        self.saldo = saldo
    def tambah_saldo(self,jumlah):
        self.saldo += jumlah
k = akunBRi('ubed',9010)
print(f'ini saldo si {k.nama} yaitu = {k.saldo}')
k.tambah_saldo(90000)
print(f'ini saldo si {k.nama} setelah di tambah yaitu = {k.saldo}')

class memberBelanja :
    def __init__(self,nama,saldo,point = 0):
        self.nama = nama
        self.saldo = saldo
        self.point = point
    def tambah_saldo(self,jumlah):
        self.saldo += jumlah
    def belanja(self,total):
    
