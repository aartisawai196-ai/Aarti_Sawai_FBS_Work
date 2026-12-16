# write a python program to  generate a dictionary that contains numbers(between 1 to n) in the form of (x,x*x)
n=int(input("Enter numbers :"))
d={}
for i in range(1,n+1):
    d[i]=i*i
print(d)