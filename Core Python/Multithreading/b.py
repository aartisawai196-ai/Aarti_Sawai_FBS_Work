from threading import Thread
import time
def num():
    
    for i in range(1,11):
        print(i)
        time.sleep(i)
    
def alpha():
    for i in range(65,92):
        print(chr(i))
        time.sleep(i)

t1=Thread(target=num)
t2=Thread(target=alpha)

t1.start()
t2.start()