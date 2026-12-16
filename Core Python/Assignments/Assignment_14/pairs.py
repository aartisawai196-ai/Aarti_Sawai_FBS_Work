# write a python program to find all pairs of elements in a list whose sum is equal to given value

l=[10,20,15,15,90,50,12,18,7,6,5,5]
n=int(input("Enter number :"))
sum=0
new=[]
for i in range(len(l)-1):
    if (i+(i+1))==n:
        new.append([i,i+1])
print(new)