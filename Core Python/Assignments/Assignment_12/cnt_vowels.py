# 5. Python Program to Count the Number of Vowels in a String
s=input("Enter string")
cnt=0
for i in s:
    if i in 'AEIOUaeiou':
        cnt+=1

print(f'No of Vowels are {cnt}')
