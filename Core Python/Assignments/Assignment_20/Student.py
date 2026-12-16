# #create a package "SY" which has class symarks (computer Total,maths total,Electronics total)
# create another package "Ty" which  has a class TYMarks (Theory,Practical)
# create object of student class(Outside sy and ty package) having roll number 
# name,symarks and tymarks add the marks of sy and ty computer subjects and calculate grade("A" for>=70,"B" for>=60,
# "C" for>=50,"Pass class" for>=40, else "FAIL") and display the result of the student in proper format
from SY.sym import Symarks
from TY.tym import Tymarks
class Student(Symarks,Tymarks):
    Grade=""
    # s=Symarks(80,50,70)
    # t=Tymarks(90,70)
    def __init__(self,rno,name,symarks,tymarks,computer_total,math_total,electronic_total,theory,practical):
        super().__init__(computer_total,math_total,electronic_total)
        super().__init__(theory,practical)
        self.rno=rno
        self.name=name
        self.symarks=symarks
        self.tymarks=tymarks

        if self.tymarks>=70:
            Student.Grade="A"
        elif self.tymarks>=60:
            Student.Grade="B"
        elif self.tymarks>=50:
            Student.Grade="C"
        elif self.tymarks>=40:
            Student.Grade="Pass"
        else:
               Student.Grade="FAIL"

    def __str__(self):
               return super.__str____str__()+f'Student roll no{self.rno} student name {self.name} students symmarks{self.symarks} student tymarks{self.tymarks} Student grade {Student.Grade}'
        
    def cal_computer(self):
             self.symarks=self.computer_total+self.electronic_total
    def cal_marks(self):
             self.tymarks=self.theory+self.practical


st=Student(101,'aarti',80,90,90,75,90,90,80)

print(st)

        
        