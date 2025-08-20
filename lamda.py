# def nama(kiw)
# annjay = lambda kiw = kiw*82

#rumus
# output = lamda argumen :argumen*82

kuadrat = lambda angka : angka**3
print(kuadrat(2))

pangkat = lambda angka,kiw : angka**kiw
print(pangkat(4,4))

data_angka = [1,2,3,4,5,6,7,8]
datanew = list(filter(lambda x:x<5 , data_angka))
print(datanew)

nama_list = ['ubd','kiww','rorrr']
nama_list.sort(key=lambda nama:len(nama))
print(nama_list)


data_genap = list(filter(lambda x:x %2 == 0,data_angka))
print(data_genap)


data_ganjil = list(filter(lambda x:x %2 != 0,data_angka))
print(data_ganjil)

kata = ['pisang', 'apel', 'jeruk', 'mangga']
kata.sort(key= lambda nama:len(nama))
print(kata)

angka = [10, 15, 20, 25, 30, 35]
angka_ganjil = list(filter(lambda x:x %2 != 0,angka))
print(angka_ganjil)

def angka_kuadrat(kuadrat):
    kuadrat = []
    for i in kuadrat:
        kuadrat.append(i**2)
        return kuadrat
data = [2, 4, 6, 8]
hasil = angka_kuadrat(data)
print(hasil) 
