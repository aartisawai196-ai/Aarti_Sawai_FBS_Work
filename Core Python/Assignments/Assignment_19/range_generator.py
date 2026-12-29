def my_range(start,stop,step=1):
    while start<stop:
        yield start
        start+=step

x=my_range(1,10)
for i in x:
    print(i,end=" ")