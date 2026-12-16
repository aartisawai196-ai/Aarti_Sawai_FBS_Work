from emp import Employee
class Hr(Employee):
    def __init__(self, id, name, sal,com):
        super().__init__(id, name, sal)
        self.com=com

    def __str__(self):
        return super().__str__()+ f'com={self.com}'
        
    # def getCom(self):
    #     return self.com
    # def setCom(self,ncom):
    #     self.com=ncom
    # def display(self):
    #     super().display()
    #     print(f"Com= {self.com}")
    

# e=Employee(1,"Rahul",234556)
# h=Hr(13,"Haraman",557474,100)
