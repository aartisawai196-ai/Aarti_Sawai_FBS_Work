from abc import ABC,abstractmethod
class Tymarks(ABC):
    def __init__(self,theory,practical):
        self.theory=theory
        self.practical=practical

    def __str__(self):
        return f'Theory marks{self.theory} practical marks{self.practical}'
    @abstractmethod
    def cal_marks(self):
        pass

