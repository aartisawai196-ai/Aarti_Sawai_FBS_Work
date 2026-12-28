#write a python program to remove the characters from odd index values in string
s="rbnb college shrirampur"
new=""
for i in range(1,len(s)+1):
    if i%2!=0:
        
        new+=s[i:i+1]
    
        
print(new)