try:
    class Student:
        def __init__(self,name,marks):
            self.name=name
            self.marks=marks

        def __str__(self):
            return f'{self.marks}{self.name}'

    s1=Student('aarti',80)
    s2=Student('bali',70)
    s3=Student('vaishii',60)
    s4=Student('ashii',50)
    # print(s1,s2,s3,s4)
    l=[str(s1),str(s2),str(s3),str(s4)] 
    print(l)
    for p in range(len(l)-1):
        for i in range(len(l)-1-p):
            if l[i]>l[i+1]:
                l[i],l[i+1]=l[i+1],l[i]
    print(l)

    f=open("xyz.txt","w")
    f.write(str(l))
    print("success")
except Exception as e:
    print(e)