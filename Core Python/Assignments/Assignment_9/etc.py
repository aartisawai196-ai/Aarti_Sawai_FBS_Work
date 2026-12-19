def Num(n):
    if n==0:
        return
    print(n)
    Num(n-1)
    print("hello")
Num(5)