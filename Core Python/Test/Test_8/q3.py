f=open("abc.txt","r")
wcount=0
lines=f.readlines()
for line in lines:
    wcount=wcount+len(line.split())
print(wcount)