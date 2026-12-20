def fun(n,s):
    if s==4:
        return
    fun(n,s+1)
    print(n*s)
fun(5,1)