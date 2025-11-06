a = {"apel","ceri","durian"}
b = {"apel","jeruk"}
a.symmetric_difference_update(b)
print(a)
a.intersection_update(b)
print(a)
a =['apel','pisang','cerry']
a[2]="manggis"
a.insert(2,"semangka")

a.sort()
print(a)
a= ("apel","melon","mangga","leci")
x = list(a)
x.insert(1,"lemon")
a = tuple(x)
x.pop(2)
print(a)
setA = {"apel","jeruk","mangga","durian"}
for item in setA :
    print(item)
print("jeruk"in setA)    
print("pisang"in setA)
