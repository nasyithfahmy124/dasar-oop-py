def say_hello(nama,pesan = 'halo geng'):
    print(f'kiw kiw  {nama},{pesan}')
say_hello('ubed','aku  ganteng')

def matematika(angka,pagkat = 4):
    hasil = angka**pagkat
    return hasil
a = matematika(7,)
print(a)

def sambutan(nama ,ucaapan = "selamat datang"):
    print(f'haiii {nama},{ucaapan}')
sambutan('budi')
sambutan('budi','gua cool')

def luas_persegi_panjang(panjang, lebar=10):
    menghtung = panjang * lebar
    return menghtung
a = luas_persegi_panjang(7)
print(a)
b  = luas_persegi_panjang(5,90)
print(b)

def cetak_baris(teks, jumlah=3):
    for _ in range(jumlah):
        print(teks)
cetak_baris('kiw')
cetak_baris('anjay',2)

def hitung_diskon(harga, diskon=0.1):
    hasil = (diskon) * harga
    total = harga - hasil
    return total
x = hitung_diskon(10000)
print(x)
i = hitung_diskon(80000,0.4)
print(i)

def cetak_bintang(jumlah=5):
    for i in range(1, jumlah + 1):
        print('*' * i)
cetak_bintang(1000000)