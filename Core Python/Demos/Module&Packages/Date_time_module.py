import datetime
d=datetime.datetime.now()
print(d)
print(d.date())
print(d.time())

import time
print(time.time())
print(time.ctime())


for i in range(1,10):
    print(i)
    time.sleep(2)