from stude import Student
class EngStudent(Student):
    def __init__(self, rno, name, per,cgpa):
        super().__init__(rno, name, per),
        self.cgpa=cgpa

    def __str__(self):
        return super().__str__()+f'Students CGPA{self.cgpa}'