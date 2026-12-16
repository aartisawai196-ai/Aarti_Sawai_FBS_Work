# 
l=[1,2,3,4,5,6,7,8,9,1,2,3,6,8,9]
evn=[]
odd=[]
for i in l:
    if i%2==0:
        evn.append(i)
    else:
        odd.append(i)
print(f'Even numbers are {evn}')
print(f'odd numbers are {odd}')