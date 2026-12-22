# Traditional method by using for loops
# n=2
# for i in range(2,n):
#     if n%i==0:
#         print("not")
#         break
# else:
#     print("prime")

# By using Recursion
def prime(n,i):
    if n%i==0:
        return 0
    return prime(n%i,i+1)

print(prime(5,2))
