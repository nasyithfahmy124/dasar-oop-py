def header():
    print('===PROGAM MENGHITUNG PERSEGI PANJANG===')
    print("KELILING DAN LUAS")
    print("--"*35)

def input_user():
    lebar = int(input('masukan lebarnya:'))
    panjang = int(input("masukan panjangnya:"))
    return lebar,panjang

def hitung_luas(lebar,panjang):
    return panjang * lebar

def hitung_kel(lebar,panjang):
    return 2 *(panjang + lebar)

while True:
    header()
    lebar,panjang = input_user()

    pilih = input("1(luas) 2.(keliling)")
    if pilih == '1':
        luas = hitung_luas(lebar,panjang)
        print("hasilnya luasnya  :",luas)
    elif pilih == '2':
        keliling = hitung_kel(lebar,panjang)
        print("hasil lebarnya :",keliling)

    islanjut = input("apakah mau lanjut(y/n)")
    if islanjut == 'n':
        break
print("progam selesai")