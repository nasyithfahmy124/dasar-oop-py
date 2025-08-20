def tes(**kwargs):
    nama = kwargs['nama']
    umur = kwargs['umur']
    print(f"halo nama saya {nama} umur saya {umur}")

tes(nama='budi', umur=19) 

def tampilkan_siswa(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} : {value}")
tampilkan_siswa(nama="Rina", kelas="10A", umur=16)

def jumlah_data(**kwargs):
    mapel = kwargs['mapel']
    nilai = kwargs['nilai']
    print(f"mapel : {mapel}")
    print(f"nilai : {nilai}")
    jumlah_data = len(kwargs)
    print(jumlah_data)
jumlah_data(mapel = 'mtk',nilai = 10)
print("=="*46)



def validasi_siswa(**kwargs):
    for key,value in kwargs.items():
        print(f'{key}:{value}')
    if kwargs['umur'] > 17:
        print("umur sudah di atas 17")
    else:
        print("umur belum 17")


validasi_siswa(nama="Aldi", umur=18, kelas="12B")

def info_produk(**kwargs):
    for key,value in kwargs.items():
        print(f'{key}:{value}')
    if "diskon" in kwargs:
        print(f'diskon : {kwargs['diskon']}')  
    else:
        print("diskon : tdk ada")  

info_produk(nama="Laptop", harga=5000000, stok=10)


print("=="*46)
def total_belanja(**kwargs):
    for key,value in kwargs.items():
        print(f'{key}:{value}')
    total = sum(kwargs.values())
    print("total belanja : ",total)

total_belanja(beras=50000, gula=20000, sabun=10000)

