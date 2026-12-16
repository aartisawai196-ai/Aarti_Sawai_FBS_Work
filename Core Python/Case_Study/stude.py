class Student:
    def __init__(self,rno,name,per):
        self.rno=rno
        self.name=name
        self.per=per

    def __str__(self):
        return f'Student Roll no{self.rno} Student name={self.name} student per={self.per}'

class EngStudent(Student):
    def __init__(self, rno, name, per,cgpa):
        super().__init__(rno, name, per),
        self.cgpa=cgpa

    def __str__(self):
        return super().__str__()+f'Students CGPA{self.cgpa}'

class MediaclStudent(Student):
    def __init__(self, rno, name, per,Grade):
        super().__init__(rno, name, per)
        self.Grade=Grade

    def __str__(self):
        return super().__str__()+f'Students Grade={self.Grade}'

    