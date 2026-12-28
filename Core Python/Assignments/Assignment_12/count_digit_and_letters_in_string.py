#write a python program to count number of digits and letters in a string

s="aartii69"
l=0
d=0
for i in s:
    if i in "0123456789":
        d+=1
    elif i in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ":
        l+=1
print(f"Number of digits are  present in a string :{d}")
print(f"Number of Letters  are present in a string :{l}")

