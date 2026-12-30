# WAP to calculate sum of Seasries by usinmg recursion
def sos(n):
    if n==0:
        return 0

    #print(n)
    return n + sos(n-1)

print(sos(3))