# 6. Python Program to Take in a String and Replace Every Blank Space
# with Hyphen

s=input("Enter String ::")
for i in s:
    if i==' ':
        new=s.replace(" ",'-')
print(new)