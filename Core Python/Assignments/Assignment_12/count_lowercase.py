#write a program to count lowercase characters in string 
s="aartiSAWAI"
LowerCase=0
for i in s:
    if i in "abcdefghijklmnopqrstuvwxyz":
        LowerCase+=1
print(LowerCase)