#Write a program to calculate no of words and no of characters present in the string
s="believe in god"
word=1
ch=0
for i in s:
    if i==" ":
        word+=1
    else:
        ch+=1

print(f'Number of Words are : {word} \n Number of characters are : {ch}')