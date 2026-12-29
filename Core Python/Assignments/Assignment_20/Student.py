# #create a package "SY" which has class symarks (computer Total,maths total,Electronics total)
# create another package "Ty" which  has a class TYMarks (Theory,Practical)
# create object of student class(Outside sy and ty package) having roll number 
# name,symarks and tymarks add the marks of sy and ty computer subjects and calculate grade("A" for>=70,"B" for>=60,
# "C" for>=50,"Pass class" for>=40, else "FAIL") and display the result of the student in proper format

from SY.sym import Symarks
from TY.tym import Tymarks
class Student:
    def __init__(self,rno,name,sy,ty):
          
        self.rno=rno
        self.name=name
        self.sy=sy
        self.ty=ty

    def display(self):
              ty_total=self.ty.theory+self.ty.practical
              total=self.sy.computer_total+ty_total
              per=total/200*100
              if per>=70:
                Grade="A"
              elif per>=60:
                Grade="B"
              elif per>=50:
                Grade="C"
              elif per>=40:
                Grade="Pass"
              else:
                Grade="FAIL"

              print("------------Student Result----------")
              print("Roll no :",self.rno)
              print("Name :",self.name)
              print("SY computer :",self.sy.computer_total,"/100")
              print("TY Computer:",ty_total,"/100")
              print("Total :",total,"/200")
              print("Percentage :",per)
              print("Grade :",Grade)


rno=int(input("Enter students roll no"))
name=input("Enter students name")
sy=Symarks(80,75,80)
ty=Tymarks(65,25)

s=Student(rno,name,sy,ty)
s.display()      
        