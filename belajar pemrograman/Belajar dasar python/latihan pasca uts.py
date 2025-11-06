#1
"""username_admin = "SMAPastiPintar"
password_id = "!ndonesiaMaju2045"
kesempatan = 3

for i in range(kesempatan):
    username = print(input("Masukkan Username:"))
    password = print(input("MasukkanPassword:"))
    if username== username_admin and password ==  password_id:
        print("Login Berhasil! Selamat datang di sistem SMA Pasti Pintar!")
        break
    else:
        sisa = kesempatan - (i + 1)
        if sisa > 0 :
            print(f"Login Salah! Kesempatan tersisa {sisa} kali lagi.")
        else:print("Akses ditolak. Anda telah gagal login 3 kali. Silakan hubungi admin IT untuk mereset password")
#2
NIM=int(input("masukan nomor 3 akhir NIM:"))
if NIM == "001-005":
    if NIM%2==1:
        print("Silakan masuk ke kelas K1")
    else: print("silakan masuk ke K2")
elif NIM == "051-100":
    if NIM % 2==1:
        print("Silakan masuk ke kelas K3")
    else: print("silakan masuk ke K4")
elif NIM =="101-150":
    if NIM % 2 ==1:
        print("silakan masuk ke K5")
    else:("silakan masuk ke K6")
elif NIM >150:
    if NIM%2==1:
        print("silakan mauk ke kelas K7")
    else: print("silakan masuk ke kelas K8")
#3
total_meningkat= 0
tidak_meningkat_beruntun = 0
nilai_sebelumnya= int(input("masukan nilai sebelumnya:"))
while True:
    nilai_sekarang = int(input("masukan nilai sekarang:"))
    if nilai_sekarang>nilai_sebelumnya:
        total_meningkat+= nilai_sekarang
        tidak_meningkat_beruntun=0
    else:
        tidak_meningkat_beruntun+=1
    nilai_sebelumnya=nilai_sekarang
    if tidak_meningkat_beruntun ==3:
        break
if total_meningkat<5:
    kategori = "kurang"
elif 5< total_meningkat <=10 :
    kategori="cukup"
else:kategori="bagus"
print("total nilai yang meningkat:",int(total_meningkat))
print("kategori:",kategori)"""
#4
jumlah = int(input("masukan jumlah Siswa:"))
nama_semua = []
semua_nilai =[]
for i in range(jumlah):
    nama=input("masukan nama:")
    nilai=int(input("masukan nilai:"))
    nama_semua.append(nama)
    semua_nilai.append(nilai)
print("=======data siswa=======")
for i in range(jumlah):
    print(f"nama:{nama_semua[i]}")
    print(f"nilai:{semua_nilai[i]}")
print("=====laporan ujian harian=====")
print(f"total nilai siswa :", sum(semua_nilai))
print(f"rata-rata nilai:",sum(semua_nilai)/jumlah)
print(f"siswa dengan nilai tertinggi:",semua_nilai[0] )
