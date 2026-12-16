# write  a program to remove all the vowels from string (take input from user)

s=input("Enter string :")
s.lower()
# s2=""
# for ch in s:
#     if ch=="a" or ch=="e" or ch=="i" or ch=="o" or ch=="u":
#         continue
#     else:
#         s2+=ch
# print(s2)

l=["" if ch=="a" or ch=="e" or ch=="i" or ch=="o" or ch=="u" else ch for ch in s]
print("".join(l))      
        

        