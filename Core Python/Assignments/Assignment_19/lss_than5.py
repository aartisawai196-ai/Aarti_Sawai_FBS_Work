# Find all of the words in a string that are less than 5 letters (take input from user)
s="I Love python Programmming very muchhh"
l=s.split()
new=[]
for i in l:
    if len(i)<5:
        new.append(i)
print(new)

li=[i for i in l if len(i)<5]
print(li)

