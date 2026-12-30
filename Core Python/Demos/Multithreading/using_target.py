from time import sleep
from threading import Thread

class Demo:
    def fun1(se):
        for i in range(4):
            print("I am from fun1")
            sleep(1)

    def fun2(name):
            for i in range(4):
                print("I am from fun2",name)
                sleep(1)

d=Demo
t1=Thread(target=d.fun1)
t2=Thread(target=d.fun2,args=("ash",))
t1.start()
t2.start()