n=int(input("Enter number"))
no=str(n)
if len(no)==10:
    print("number is 10 digit")
    while n>0:
        d=n%10
        print(d)
        

else :
    print("number is not 10 digit")