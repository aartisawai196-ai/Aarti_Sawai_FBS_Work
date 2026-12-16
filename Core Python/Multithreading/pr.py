from threading import Thread,Lock
class Bank:
   balance=1000
   lock=Lock()   
   def withdraw(self,amt):
        Bank.lock.acquire()
        if Bank.balance>=amt:
            print(f"processing {amt}")
            old=Bank.balance
            Bank.balance=old-amt
            print(f'withdrawl {amt} is successful')     
        else:
            print(f"Insufficient {amt}")
        Bank.lock.release()

b=Bank()
t1=Thread(target=b.withdraw,args=(700,))
t2=Thread(target=b.withdraw,args=(500,))
t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance ",Bank.balance)

