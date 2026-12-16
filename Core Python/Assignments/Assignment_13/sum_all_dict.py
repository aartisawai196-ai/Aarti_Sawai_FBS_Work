# write a python program to sum all the items in dictionary
d={1:10,2:20,3:30,4:40,5:50}
sum=0

for v in d.values():
    sum+=v

print(f'sum of dictionary is {sum}')

