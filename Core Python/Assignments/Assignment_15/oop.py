class stud:
    def __init__(self,id,name,marks):
        self.id=id
        self.name=name
        self.marks=marks

    def show(self):
        print(f"Student id :{self.id}")
        print(f"Student Name :{self.name}")
        print(f"Student Marks :{self.marks}")

s1=stud(101,'Aarti',80)
s1.show()
