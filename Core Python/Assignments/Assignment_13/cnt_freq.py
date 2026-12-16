# write a program to count the frequency of words appearing in a string using a dictionary
s="I am am I busy is is that"
l=s.split()
d={}
for i in l:
    d[i]=l.count(i)
print(d)
