from threading import Thread
class Demo:
    def sq(self,no):
        print(no**2)
    def cube(self,no):
        print(no**3)

d=Demo()
t1=Thread(target=d.sq,args=(7,))
t2=Thread(target=d.cube,args=(5,))

t1.start()
t2.start()