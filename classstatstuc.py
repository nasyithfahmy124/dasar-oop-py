# class hero:
#     __jumlah = 0 
#     def __init__(self,nama):
#         self.__name = nama
#         hero.__jumlah += 1
# sniper = hero('sniper')
# print(hero.__jumlah)
# rikimaru = hero('rikimaru')
# drowranger = hero('drowdanger')


#soal 1 
class calculator:
    @staticmethod
    def jumlah(a,b):
        return f' ini penjumlahan = {a + b}, pengurangan {a-b}'
print(calculator.jumlah(9,6))

class suhu:
    @staticmethod
    def cKEf(c):
        return (c * 9/ 5 + 32)
print('ini  merupakan suhu c ke f',suhu.cKEf(9))

class f:
    @staticmethod
    def FkeC(f):
        return (f - 32) * 5/9
print(f.FkeC(1000))





