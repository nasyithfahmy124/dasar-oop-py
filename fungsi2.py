def konversi_suhu(nilai, jenis="CtoF"):
    if jenis == "CtoF":
        hasil = (nilai * 9/5) + 32
    elif jenis == "FtoC":
        hasil = (nilai - 32) * 5/9
    else:
        return "Jenis konversi tidak dikenal"
    return hasil
a = konversi_suhu(30)
print(a)


def biaya_parkir(jam, tarif_per_jam=2000):
    if jam < 1 :
        jam == 1
    total_biaya = jam * tarif_per_jam
    return total_biaya

total = biaya_parkir(30)
print(f"total parkir selama 40 jam yaitu : {total}")

def hitung_bmi(berat, tinggi):
    tinggi = tinggi / 100  # Konversi cm ke meter
    BMI = berat / (tinggi ** 2)

    if BMI < 18.5:
        kategori = "Kurus"
    elif 18.5 <= BMI < 25:
        kategori = "Normal"
    elif 25 <= BMI < 30:
        kategori = "Gemuk"
    else:
        kategori = "Obesitas"

    print(f"Anda dalam kategori: {kategori}")
    return BMI, kategori

x = hitung_bmi(90, 170)
print(f'Hasil perhitungan BMI: {x[0]:.2f}')

def hitung_diskon(total_belanja, diskon=10):
    total = (diskon / 100) * total_belanja
    hasil = total_belanja - total
    return hasil
d = hitung_diskon(100000)
print(d)


