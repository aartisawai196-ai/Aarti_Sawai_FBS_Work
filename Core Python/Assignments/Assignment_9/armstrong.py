#WAP to check given no is armstrong or not by using recursion
def arm(n,original,s):
    if n==0:
        return s==original
        
    d=n%10

    return arm(n//10,original,s+d**3)

if arm(153,153,0):
    print("Armstrong number")
else:
    print("Not Armstrong number")