num=100
for i in range(10):
    for j in range(10):
        if i%2==0:
            print(f'{num-j:3}',end=" ")
        else:
            print(f'{num-9+j:3}',end=" ")
    num-=10
    print()