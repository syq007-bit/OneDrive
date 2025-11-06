NIM= int(input("Input 3 digit NIM terakhir :"))
if NIM >1 and  NIM <50:
    if NIM%2==1:
     print("Silakan masuk ke kelas K1")
    else:print("silakan masuk ke kelas K2")
elif NIM >51 and  NIM<100:
    if NIM%2==1:
     print("Silakan masuk ke kelas K3")
    else:print("silakan masuk ke kelas K4")
elif NIM >101 and  NIM<150:
    if NIM%2==1:
     print("Silakan masuk ke kelas K5")
    else:print("silakan masuk ke kelas K6")
elif NIM >151 :
    if NIM%2==1:
     print("Silakan masuk ke kelas K7")
    else:print("silakan masuk ke kelas K8")
else:print("masukan bilangan positif")