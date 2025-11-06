#1
def fibonacci(n):
    a,b =0,1
    hasil=[]
    for i in range(n):
        hasil.append(a)
        a,b = b, a+b
    return hasil
n = (int(input("masukan jumlah deret fibonacci:")))
print(f'deret fibonacci sebanyak:{n}', fibonacci(n))
#2
def input_user():
    jari_jari= int(input("masukan jari-jari:"))
    tinggi = int(input('masukan tinggi:'))
    return jari_jari,tinggi
def volume_tabung(jari_jari,tinggi):
    return round(3.14*jari_jari*tinggi)
JARI_JARI,TINGGI = input_user()
VOLUME = volume_tabung(JARI_JARI,TINGGI)

print(f"hasil perhitungan volume:sekitar  {VOLUME}  (hasil pembulatan)")
#3

def total_rata_rata_angka():
    nilai=[]
    print("masukan nilai jika ingin mengahiri ketik selesai")
    while True:
        data = input("masukan angka:")
        if data.lower() =="selesai":
            break
        try:
           nilai.append(float(data))
        except ValueError:
             print("input tidak valid masukan angka atau ketik selesai")
    
    total = sum(nilai)    
    rata_rata = total/len(nilai)
    print(f"nilai total:{total}")
    print(f"nilai rata-rata:{rata_rata}")

total_rata_rata_angka()


    
    
