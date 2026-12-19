def fun(n):
    if n==0:
        return
    print("A",n)
    fun(n-1)
    print("B",n)

fun(3) #  A 3 
        # A 2
        # A 1
        # B 1
        # B 2
        # B 3   