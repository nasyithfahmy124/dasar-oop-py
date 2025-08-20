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


class buku:
    def __init__(self,name,harga,penerbit):
        self.nama = name
        self.harga = harga
        self.penerbit = penerbit
b1 = buku('3726',70000,'angga')
print(b1.__dict__)


class AkunBNI:
    def __init__(self,nama,saldo):
        self.pemilik = nama
        self.uang = saldo
    def tambah(self,tambah):
        self.uang +=  tambah
    def kurang(self,kurang):
        if self.uang  >= kurang:
            self.uang -=  kurang
        else:
            print('saldo tidak cukup')
akunnew = AkunBNI('budi',50000)
print(f'ini saldo awal : {akunnew.uang}')
akunnew.tambah(20000)
print(f'ini saldo ke 2 : {akunnew.uang}')
akunnew.kurang(10000)
print(f'ini saldo ke 3 : {akunnew.uang}')


class akunBRI:
    def __init__(self,pemilik,saldo):
        self.nama = pemilik
        self.saldo = saldo
    def menambah_saldo(self,jumlah):
        self.saldo += jumlah
nama = input('siapa namanya :')
saldo = int(input('mau menambahkan saldo berapa :'))
akun1 = akunBRI(nama,saldo)
print(f'ini saldo awal : {akun1.saldo}')
tambah = int(input('mau menambahkan saldo berapa : '))
akun1.menambah_saldo(tambah)
print(f'ini saldo akhir : {akun1.saldo}')