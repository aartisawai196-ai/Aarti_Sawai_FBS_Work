import pickle
class Student:
    cnt=0
    def __init__(self,rno,name):
        self.rno=rno
        self.name=name
        Student.cnt+=1

    def getrno(self):
        return self.rno

    def setrno(self,newrno):
        self.rno=newrno

    def getname(self):
            return self.name
    
    def setrno(self,newrname):
            self.name=newrname

    # def __str__(self):
    #      return f'student rno {self.rno} student name  {self.name}'\

    def display(self):
         print(f'student rno {self.rno} student name={self.name}')


s1=Student(101,'Abc')
s2=Student(102,'xyz')
s3=Student(103,'bali')
s1.display()
s2.display()
s3.display()
# print(s1,s2,s3)
print(Student.cnt)

# f=open("abc.dat","wb+")
# pickle.dump(s1,f)

# f=open("abc.dat","rb+")
# d=pickle.load(f)
# d.display()

# f=open("abc.dat","wb+")
# l=[str(s1),str(s2),str(s3)]
# for i in l:
#      pickle.dump(i,f)

# f=open("abc.dat","rb+")
# l=[str(s1),str(s2),str(s3)]
# for i in l:
#      pickle.load(f)


f=open("abcd.dat","wb+")
l=[s1,s2,s3]
pickle.dump(l,f)
f.seek(0)
d=pickle.load(f)
for i in d:
     i.display()
