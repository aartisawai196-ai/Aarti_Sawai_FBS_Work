#Merge two dictionaries
d1={'a':10,'b':20,'c':30}
d2={'b':5,'c':15,'d':40}
res={}
for i in d1:
    if i in d2:
        res[i]=d1[i]+d2[i]
    else:
        res[i]=d1[i]

for i in d2:
    if i not in d1:
        res[i]=d2[i]
print(res)