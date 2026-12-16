# implement a generator function that  yeilds palindrome numbers palindromes are 
# that read the same backward as forward (eg 121 1331)
no=int(input("Enter number"))
n=no
rev=0
ld=0
def palindrome(no):
    while no>0:
        ld=no%10
        rev+=ld
        no=no//10
        print(rev)
    if n==rev:
        print("yes")

palindrome(no)
