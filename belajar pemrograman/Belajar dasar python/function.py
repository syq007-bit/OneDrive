""""fungsi dalam python"""
def hello_world():
    print("hello world")
    print("selamat datang di dunia")
hello_world()
hello_world()
""""fungsi dengan argument"""
def hello_world(nama):
     print(f'selamat datang di dunia wahai {nama}')
hello_world("asep")
hello_world("otong")
def tambah(angka_1,angka_2):
     hasil = angka_1 + angka_2
     print(f'{angka_1}+{angka_2}={hasil}')
tambah(3,5)
def say_hi(list_peserta):
     data_peserta =list_peserta.copy()
     for peserta in data_peserta:
          print(f"yang terhormat {peserta}")
player =["kudus","simons","van de ven"]
say_hi(player)
""""fungsi dengan return"""
def kuadrat(masukan):
     keluaran = masukan**2
     return keluaran
y = kuadrat(4)
print(y)
print(kuadrat(2))
print(10 + kuadrat(5))
def plus(angka_1,angka_2):
     return angka_1 + angka_2
print(plus(3,5))
a= plus(30,9)
print(a)
def operasi_matematika(angka_1,angka_2):
     tambah = angka_1 + angka_2
     kurang = angka_1 - angka_2
     kali = angka_1* angka_2
     bagi = angka_1/angka_2
     return tambah,kurang,kali,bagi
k,l,m,n = operasi_matematika(7,9)
print(f'hasil tambah ={k}')
print(f'hasil tambah ={l}')
print(f'hasil tambah ={m}')
print(f'hasil tambah ={n}')
""""fungsi default"""
#contoh 1
def fungsi(nama="ganteng"):
     print(f'hello {nama}')
     
fungsi("biawak")
fungsi()
#contoh 2
def  panggil_dia(nama,pesan="apa kabar?"):
     print(f'hai {nama},{pesan}')
panggil_dia('ucup','kamu ganteng')
panggil_dia("ucup")
#contoh 3
def pangkat(angka,pangkat):
     hasil = angka**pangkat
     return hasil
print(pangkat(3,2))
hasil = pangkat(angka=3,pangkat=5)
print(hasil)
#contoh 4
def pertambahan(angka1=1,angka2=2,angka3=3,angka4=4):
     hasil=angka1+angka2+angka3+angka4
     return hasil
print(pertambahan())
print(pertambahan(angka4=7))