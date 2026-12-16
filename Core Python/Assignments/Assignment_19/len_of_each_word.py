# use a dictionary comprehension to count the length of each word in a sentensce(take user inpput)
s=input("Enter the string")
splited_list=s.split()
d={}
print(splited_list)
for i in splited_list:
    d[i]=len(i)
print(d)


dict={i:len(i) for i in splited_list}
print(dict)
