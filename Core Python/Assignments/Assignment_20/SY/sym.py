from abc import ABC,abstractmethod
class Symarks(ABC):
    def __init__(self,computer_total,math_total,electronics_total):
        self.computer_total=computer_total
        self.math_total=math_total
        self.electronics_total=electronics_total

    def __str__(self):
        return f'Computer Total{self.computer_total} math total {self.math_total}electronics total{self.electronics_total}'
    
    @abstractmethod
    def cal_computer(self):
        pass       