#find the largest element without using max()

l=[2,7,4,3,7,9,6,43,6,789,4,3]
largest=l[0]
for i in range(len(l)):
    if l[i]>largest:
        largest=l[i]
print(f"Largest is {largest}")