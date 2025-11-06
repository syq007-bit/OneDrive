def input_username():
    return  input("username:")
     
def input_password():
    return  input("password:")
     
def username():
    return  "Daspro2023"
     
def password():
    return "Latihan"
    
def kesempatan():
   return 3
kesempatan_login= kesempatan
for i in range(kesempatan_login()):
    username_input = input_username()
    username_password = input_password()
    if   username_input== username() and username_password == password():
        print('selamat login berhasil')
        break
    else: 
        sisa = kesempatan() - (i+1)
        if sisa>0:
            print(f"login gagal kesempatan anda {sisa} kali lagi")
        else: print("kesempatan anda hasil silahkan reset password kembali ")


