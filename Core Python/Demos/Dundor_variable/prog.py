class Student:
    def __init__(self,rno,name):
        self.rno=rno
        self.name=name

    def getrno(self):
        return self.rno

    def setrno(self,newrno):
        self.rno=newrno

    def getname(self):
            return self.name
    
    def setrno(self,newrname):
            self.name=newrname

    def __str__(self):
         return f'student rno {self.rno} student name  {self.name}'


s=Student(101,'Abc')
print(s)

f=open("abc.txt","w+")
f.write(str(s))
print(f.read())
print("success")