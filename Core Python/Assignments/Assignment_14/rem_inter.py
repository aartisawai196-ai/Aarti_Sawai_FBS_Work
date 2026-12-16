# write a python program to remove the intersection of a second set with first set

f={1,2,3,4,5,6,7}
s={1,2,3,4,6,7,89,678,9,10}
rem=[]

for i in f:
    if i not in s:
        rem.append(i)

for j in s:
    if j not in f:
        rem.append(j)
print(rem)
    
    
            



