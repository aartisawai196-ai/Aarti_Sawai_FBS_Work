from emp import Employee
class Dev(Employee):
    def __init__(self, id, name, sal,bonus):
        super().__init__(id, name, sal)
        self.bonus=bonus
        
    # def getBonus(self):
    #     return self.bonus
    # def setBonus(self,nbonus):
    #     self.bonus=nbonus

    def __str__(self):
        return super().__str__()+f'Bonus={self.bonus}'
        

    # def display(self):
    #     super().display()
    #     print(f"Bonus= {self.bonus}")

# e=Employee(1,"Rahul",234556)
# d=Dev(18,"Virat",747474,1000)

