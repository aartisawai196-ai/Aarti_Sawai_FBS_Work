#Write a python program to count the occurences of each word in a string

s="hi bye hi tata"
n=s.split()
cnt={}
for i in n:
    if i in cnt:
        cnt[i]+=1
    else:
        cnt[i]=1

print(cnt)





        
