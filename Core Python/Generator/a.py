# def hlo(a):
#     print(f"I am from hlo",a)
def
#     def bye():
#         print("I am from bye",a)

#     return bye

# res=hlo(10)
# res()

# # 


 decorator(a):
    print("I am in decorator")

    def wrapper(*a):
        a()
        print("I am in wrapper")
    return wrapper

@decorator
def login():
    print("login is success")

@decorator
def logout():
    print("logout")

login()
logout()
# rs=decorator()
# login()
# rs()

# rs=decorator()
# logout()
# rs()