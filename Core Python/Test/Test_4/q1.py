# write a function to which we pass a parameter and print factors of a given number
# ex factors of 12 : 1,2,3,4,6,12

def factors(num):
    for n in range(1,num+1):
        if num%n==0:
            print(n)

factors(12)
