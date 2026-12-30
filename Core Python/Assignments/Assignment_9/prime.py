# WAP to check no is prime or not using recusrion 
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
    if n<=1:
        return False

    if n%i==0:
        return False
    if i*i>n:
        return True
    
    return prime(n,i+1)

if prime(11,2):
    print("Prime")
else:
    print("Not Prime")
