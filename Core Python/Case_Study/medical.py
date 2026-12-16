from stude import Student
class MediaclStudent(Student):
    def __init__(self, rno, name, per,Grade):
        super().__init__(rno, name, per)
        self.Grade=Grade

    def __str__(self):
        return super().__str__()+f'Students Grade={self.Grade}'
