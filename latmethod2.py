class rekeningBank:
    def __init__(self,nama,saldo):
        self.nama = nama
        self.saldo = saldo
    def setor(self,tambahNilai):
        if tambahNilai > 0:
            self.saldo += tambahNilai
            print(f'saldo berhasil di tambahkan sebesar {tambahNilai}')
    def tarik(self,tarikTunai):
        if self.saldo > tarikTunai:
            self.saldo -= tarikTunai
            print(f'sisa saldo sekarang = {self.saldo}')
        else:
            print('saldo tdk cukup')
    def info(self):
        return f'informasi saldo {self.nama} dengan isi saldo {self.saldo}'
    #static
    @staticmethod
    def validasi_norek(norek):
        if str(norek).isdigit() and len(str(norek)) == 10:
            print('norek benar 10 dgit')
        else:
            return 'SALAHHH'
    @staticmethod
    def hitung_bunga(saldo,bunga= 5):
        return saldo * (bunga/100)
    
akun1 = rekeningBank('ubaid',90000)
akun1.setor(10000)
print(akun1.info())
print(akun1.setor(10909))
print(akun1.validasi_norek(1234567890))
print(akun1.hitung_bunga(akun1.saldo))

