#In selection sort we kept smallest number at the beggining and vice versa
#jevha small index ci value change hote tevha tya indexes swap karaychya astat
#ascending order
# O(n*n)
l=[1,3,5,67,8,4,6,89,0,7,10]
for i in range(len(l)-1):
    si=i
    for j in range(i+1,len(l)):
        if l[j]<l[si]:
            si=j
    l[si],l[i]=l[i],l[si]
print(f'After sorting list in ascending order {l}')



#descending order
l=[1,3,5,67,8,4,6,89,0,7,10]
for i in range(len(l)-1):
    si=i
    for j in range(i+1,len(l)):
        if l[j]>l[si]:
            si=j
    l[si],l[i]=l[i],l[si]
print(f'After sorting list in descending order {l}')