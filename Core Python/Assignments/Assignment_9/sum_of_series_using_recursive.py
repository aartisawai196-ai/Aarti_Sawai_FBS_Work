def sos(n):
    if n==0:
        return 1

    print(n)
    return n + sos(n-1)

print(sos(15))