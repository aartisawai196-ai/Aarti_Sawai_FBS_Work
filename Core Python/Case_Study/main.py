from emp_manage import EmployeeManage
class main:
    
    def login():
        uid=input("Enter userid")
        pwd=input("Enter password")

        if uid=="admin" and pwd=="1234":
            m=main
            m.showMenu()
        else:
            print("Invalid credentials...!")

    
    def showMenu():
        em=EmployeeManage()
        while True:
            print("---MENU---")
            print("1. Add Employee")
            print("2. Display Employee")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Exit")

            ch=int(input("Enter your choice"))

            if ch==1:
                # print("I am in Add Employee")
                em.addEmp()
                

            elif ch==2:
                # print("I am in Display Employee")
                em.displayEmp()

            elif ch==3:
                # print("I am in Search Employee")
                em.searchEmp()

            elif ch==4:
                # print("I am in Update Employee")
                em.updateEmp()

            elif ch==5:
                # print("I am in delete Employee")
                em.deleteEmp()

            elif ch==6:
                print("Exit")

            else:
                print("Invalid Choice ...!!!")

main.login()

