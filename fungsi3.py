def luas_persegi(sisi):
    luas = sisi * sisi
    return luas
a = luas_persegi(8)
print(f"ini hasil luas nya {a}")

def ucapan(nama):
# Output: Selamat datang, Budi!
    final = print(f"haslo selamat datang,{nama}!!!")
a = ucapan('Ubed')

def cek_ganjil_genap(angka):
    if angka %2 == 0:
        print(f"anka {angka} adalah bil,genap")
    else:
        print(f'angka {angka} adalah bil,ganil')
cek_ganjil_genap(7)

def tambah(a,b):
    return a+b
bil = tambah(9,1000)
print(f"hasil pemjumlahannya adalah:{bil}")

def maximum(a,b,c):
    terbesar = max(a,b,c)
    return(terbesar)
a = maximum(4, 7, 2)  # Output: 7
print(a)

def konversi_nilai(nilai):
    if nilai < 85 :
        print(f"kategori A")
    else:
        print("josjis")
    return nilai
print(konversi_nilai(90))

def faktorial(n):
    if n < 0:
        return "Tidak bisa menghitung faktorial bilangan negatif"
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil
a = faktorial(9)
print(a)
