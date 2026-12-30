l=[8,7,6,5,4,2,1]
for p in range(len(l)):
    for i in range(0,len(l)-1-p):
        if l[i]<l[i+1]:
            l[i],l[i+1]=l[i+1],l[i]
print(f"Second Largest is :{l[1]}")


