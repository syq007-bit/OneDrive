#Set Dan dictionary
#Set
a={"apel","jeruk","cerry","durian"}
print(a)
a={"apel","jeruk","cerry","durian","apel"}
print(a)
print(len(a))
a = {"apel",20,True,"durian",8.1}
print(a)
setA = {"apel","jeruk","mangga","durian"}
for item in setA :
    print(item)
print("jeruk"in setA)    
print("pisang"in setA)
a = {"apel","jeruk","mangga","durian"}
a.add("semangka")
print(a)
b = {"blueberry", "pisang"}
a.update(b)
print(a)
c = a.union(b)
print(c)
a = {"apel","jeruk","mangga","durian"}
b = {"blueberry", "pisang","apel","jeruk"}  
a.intersection_update(b)    
print(a)    
c = a.intersection(b)
print(c)
a.symmetric_difference_update(b)
print(a)
c=a.symmetric_difference(b)
print(c)
a = {"apel","jeruk","mangga","durian"}
b = ["blueberry", "pisang"]
a.update(b)
print(a)
a = {"apel","jeruk","mangga","durian"}
b = ("blueberry", "pisang")
a.update(b)
print(a)
a.pop()
print(a)
a.clear()
print(a)
#Dictionary
kucing ={
    "nama": "kuro",
    "umur":"3",
    "warna":"putih",
    "nama":"siro",
    "jantan":"True",
    "lucu":"True",
    "hobi":["makan","Tidur"]
}
print(kucing)
print(len(kucing))
print(kucing["nama"])
print(kucing["hobi"][1])
print(kucing.get("umur"))
print(kucing.keys())
print(kucing.values())
kucing["umur"]= 4.5
kucing["lucu"]= False
kucing["anak"]=5
kucing.update({"umur":3.5})
kucing.update({"warna":["hitam","putih"]})
x = kucing.items()
print(x)
if "nama" in kucing:
    print("ada key 'nama' pada dictionary")
kucing.pop("jantan")
print(kucing)
buah = dict(nama ="apel", warna="merah", manis="True")
print(buah)
#Latihan 1

