# Find all of the numbers from 1-1000 that have a 6 in the

# l=[]
# for i in range(1,1001):
#     if i%10==6:
#         l.append(i)
#         continue
# print(l)

l=[i for i in range(1,1001) if i%10==6]
print(l)