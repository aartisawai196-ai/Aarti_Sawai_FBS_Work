# write a python program to find elements in a givn set that are not in another set

s1={1,2,3,4,5}
s2={7,9,8,6,5,4,2}
l=[]
for i in s1:
    if i in s2:
        pass
    else:
        l.append(i)
print(f"Element are present in s1 but not in s2 {l}")