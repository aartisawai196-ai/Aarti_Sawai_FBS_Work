l=[1,2,3,4,5]
try:
    idx=int(input("Enter index"))
    print(l[idx])
except IndexError as i:
    print(i)
