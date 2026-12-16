#write python program to remove the given kety from a dictionary

d={
    "id":101,
    "name":"Aarti",
    "age":20,
    "per":90
}

key=input("Enter key to remove :")
d.pop(key,None)
print(d)