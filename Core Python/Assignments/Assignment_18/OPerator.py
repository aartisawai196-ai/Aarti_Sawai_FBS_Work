class Addition:
    def __init__(self,a):
        self.a=a

    def __add__(self, other):
        return self.a+other.a

a1=Addition(10)
a2=Addition(20)

print(a1+a2)        