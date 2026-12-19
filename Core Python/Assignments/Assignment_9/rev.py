# rev=0
# def reverse(n):
 
#      no=n
#      if no<0:
#         return

#      d=no%10
#      rev=rev*10+d
#      n=no//10
#      print(rev,n)
#      reverse(no)

# n=int(input("Enter number :"))
# reverse(n)
# print(f"reverse is {rev}")


def Num(n):
    if n==0:
        return
    print(n)
    Num(n-1)
    print("hello")
Num(5)