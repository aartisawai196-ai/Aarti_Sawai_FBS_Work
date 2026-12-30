# li=[]
# for i in range(1,100000000):
#     li.append(i)
# print((li))

def demo():
    for i in range(1,11):
        yield i
d=demo()
print(next(d))