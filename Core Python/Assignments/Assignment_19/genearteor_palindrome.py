# implement a generator function that  yeilds palindrome numbers palindromes are 
# that read the same backward as forward (eg 121 1331)
def pal():
    n=0
    while True:
        if str(n)==str(n)[::-1]:
            yield n
        n+=1
x=pal()
for i in x:
    if i>150:
        break
    print(i,end=" ")
