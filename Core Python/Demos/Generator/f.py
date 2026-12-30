#1. understand that your function is object of function class
# a=10outerfun
# print(type(a))

# def demo():
#     print("I am from demo")
# print(type(demo))

#2.we can store function in an variable
# def login():
#     print("I am from login")

# x=login
# print(x)
# x()

# 3.we can pass function as an argument to the another function

# def hello(a):
#     print("I am from hello")
#     a()

# def bye():
#     print("I am from bye")

# a=bye
# hello(a)

# 4. we can return function from another function
def hlo():
    print(f"I am in hloo")

    def bye():
        print("I am in bye")

    return bye

res=hlo()
res()

#closure one function gives  its all data after removing stackframe to its inner function thats why here the value of 10 is printing
# after removing 10
# def (a):
    # print(f"I am from outer function",a)

    # def innerfun():
    #     print("I am from inner function",a)

    # return innerfun

res=outerfun(10)
res()

