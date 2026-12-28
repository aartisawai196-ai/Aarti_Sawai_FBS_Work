#write a python program to check if the two strings are anagram or not
s1="race"
s2="care"
is_anagram=False
for i in s1:
    if len(s1)==len(s2):
        if s1.count(i)==s2.count(i):
            is_anagram=True
if is_anagram==True:
    print("Yes String is Anagram ")
else:
    print("Noo String is not Anagram")







