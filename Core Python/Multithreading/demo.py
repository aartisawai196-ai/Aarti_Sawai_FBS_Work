from time import sleep
from threading import Thread

class demo1(Thread):
    def run(self):
        for i in range(4):
            print("Wadapav")
            sleep(1)

class demo2(Thread):
    def run(self):
        for i in range(4):
            print("Pizza")
            sleep(1)

t1=demo1()
t2=demo2()

t1.start()
t2.start()

t1.join()
t2.join()

print("I am main thread")