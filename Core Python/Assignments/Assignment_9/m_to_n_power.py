# write a python program calculate m to the power n using recursion
def pow(m,n):
    if n==0:
        return 1
    return m*pow(m,n-1)
print(f'm to the power n using recursion :{pow(2,3)}')