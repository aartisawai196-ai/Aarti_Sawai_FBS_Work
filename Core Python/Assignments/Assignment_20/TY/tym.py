import Student
class Tymarks(Student):
    def __init__(self,theory,practical):
        self.theory=theory
        self.practical=practical

    def __str__(self):
        return f'Theory marks{self.theory} practical marks{self.practical}'

    def cal_marks(self):
            total_marks=self.theory+self.practical
            return total_marks

    

