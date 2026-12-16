# write a program to check if given key is exists in dictionary or not

d={
    "id":101,
    "name":"aarti",
    "age":21,
    "per":90
}
key=input("Enter key to check if it is exists or not")
flag=0
for k,v in d.items():
    if k==key:
        flag=1
        break
    else:
        flag=0

if flag==0:
    print(f'{key} does not exists')
else:
    print(f'{key} is exists with value {v}')


