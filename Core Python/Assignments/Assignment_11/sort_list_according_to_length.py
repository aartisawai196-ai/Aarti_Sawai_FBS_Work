l=['apple','hi','banana','cat','elephant']

for i in range(len(l)):
    for j in range(0,len(l)-i-1):
        if len(l[j])>len(l[j+1]):
            l[j],l[j+1]=l[j+1],l[j]

print(l)