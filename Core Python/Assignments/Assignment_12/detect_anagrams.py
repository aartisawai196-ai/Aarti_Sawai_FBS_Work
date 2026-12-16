
# s1="race"
# s2="care"
# is_anagram=False
# for i in s1:
#     if len(s1)==len(s2):
#         if s1.count(i)==s2.count(i):
#             is_anagram=True
# if is_anagram==True:
#     print("Yes String is Anagram ")
# else:
#     print("Noo String is not Anagram")







l1=[1,2,3,4,5,6]
l2=[7,6,5,4,8,9,10,11]
common=[]
for i in l1:
    for j in l2:
        if i==j:
            common.append(i)
print(common)