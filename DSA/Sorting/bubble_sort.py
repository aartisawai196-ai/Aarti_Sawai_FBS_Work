# logic
#adjacent compare krt krt last la ek largest element milto
# we kept placing largest element at the end by using passes 
#pass=len -1
#pratyek pass madhye traversing kartana pass chya no nusar i kami kami hoto
#time complexity is n2

#sorting by acsending order
l=[5,4,3,2,1,8,6,0,9]

for p in range(len(l)):
    for i in range(len(l)-1-p):
        if l[i]>l[i+1]:
            l[i],l[i+1]=l[i+1],l[i]
print(f'List after sorting by using bubble sort in ascending order {l}')


#sorting by Descending order
l=[5,4,3,2,1,8,6,0,9]

for p in range(len(l)):
    for i in range(len(l)-1-p):
        if l[i]<l[i+1]:
            l[i],l[i+1]=l[i+1],l[i]
print(f'List after sorting by using bubble sort in Descending order {l}')