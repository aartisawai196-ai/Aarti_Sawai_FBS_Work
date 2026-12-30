# WAP to reverse the number using recursion
def reverse(n,rev):
    if n==0:
        return rev
    
    return reverse(n//10,rev*10+n%10)

print(f'Reversed number using recursion : {reverse(126,0)}')

