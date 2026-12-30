# import re
# a="hii python"
# if re.search("python",a):
#     print("yes")
# else:
#     print("not")
import re
# text="I am from 123445 java batch 45 to 60"
# var=re.findall("[0-9]",text)
# print(var)

# text="abc xyzabcccd adv"
# print(re.findall("a.",text))
# print(re.findall("a..",text))
# print(re.findall("a....d",text))

# text="hi I am good hi you are okay"
# print(re.findall("^hi..",text))
# print(re.findall("[okay$]",text))

text="aa aaaabbbjka mkkljla aa aaaaa"
print(re.findall("a+",text))
print(re.findall("a*",text))

text="absbjjdsjdwufhhdjkf122324565jfghif_h-.@&cndeh89999"
print(re.findall(r'\d',text))#digits
print(re.findall(r'\D',text))#character
print(re.findall(r'\w',text))#alphanumeric values
print(re.findall(r'\W',text))#special symbols

text="aaa aaaa aaaab a aa aab"
print(re.findall("a{3}",text))

mno=input("Enter mobile no")
if re.match(r"^[789]\d{9}$",mno):
    print("Valid")
else:
    print("Invalid")

email=input("Enter email")
if re.match(r"^\w+@\w+\.\w+$",email):
    print("valid")
else:
    print("invalid")