def cetak_nama(*args):
    for nama in args:
        print("Halo", nama)

cetak_nama("Budi", "Ani", "Siti")

def hitung(*args):
    return sum(args)
    
print(hitung(2,3,2))

def total(*kiw):
    for i in kiw:
        print(f'halo {i}')

total('anjay','kiw')

def jumlahkan_semua(*args):
    return sum(args)
a = jumlahkan_semua(1, 2, 3, 4)
b =jumlahkan_semua(5, 5)
print(a)
print(b)

def jumlah_nama(*args):
    return len(args)
total = jumlah_nama("Andi", "Budi", "Cici")
print(f'total nama di tuple di atas adalah : {total}')

def huruf_besar(*args):
    b = tuple(kata.upper() for kata in args)
    return b


a = huruf_besar("python", "mantap")
print(a)

def cetak_genap(*args):
    for genap in args:
        if genap %2 == 0:
            print(genap)

cetak_genap(1, 2, 3, 4, 5, 6)

def rata_rata(*args):
    panjang = len(args)
    banyak = sum(args)
    return banyak/panjang

a = rata_rata(80, 90, 70)
print("rat rata nya adalh = ",a)

def gabungkan_kata(*kata):
    return ' '.join(kata)

# Contoh pemakaian:
kalimat = gabungkan_kata("Belajar", "Python", "itu", "seru")
print(kalimat)

def cek_data(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
    if 'Bekasi' in kwargs:
        print(' alamat :Bekasi ada di dalam data')
cek_data(nama="Budi", umur=20, alamat="Bekasi")

def rata_rata_nilai(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
    rata_rata = sum(kwargs.values())/len(kwargs)
    print(f"rata rata nilainya yaitu :{rata_rata}")

rata_rata_nilai(mtk=80, indo=70, inggris=90)

def produk_diskon(**kwargs):
    sabun_diskon = kwargs['sabun']
    setelah_diskon = 10 / 100 * sabun_diskon
    kurang = sabun_diskon - setelah_diskon
    for key,value in kwargs.items():
        print(f'sabun = {kurang}')
        print(f'odol = 15000')




produk_diskon(sabun=10000, odol=15000)




