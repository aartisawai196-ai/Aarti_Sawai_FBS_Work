# Write a program to count number of spaces in string (take input from user )

# s=input("Enter string :")
# cnt=0
# for ch in s:
#     if ch==" ":
#         cnt+=1
# print(f'no of spaces in given string is {cnt}')

s=input("Enter string :")

l=[ch for ch in s if ch==" "]
print(l)
print(len(l))