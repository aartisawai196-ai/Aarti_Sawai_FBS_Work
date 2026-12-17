from add_record import add
class Main:
    d={}
    def menu(self):
        
        while True:
            print("1. Add a record \n2. Search for a record using id \n3.Delete a Record using id \n4.Edit a record using id \n5. Display all Record")
            print("\n")
            ch=int(input("Enter Choice"))
            if ch==1:
                eid=int(input("Enter Employee id to add"))
                if eid in Main.d.keys:
                      print("Employee with this Id is already Exists...!!!")

                else:
                    ename=input("Enter Employee name to add")
                    ebasic=int(input("Enter Employee basic to add"))
                    Main.d["id"]=eid
                    Main.d["name"]=ename
                    Main.d["basic"]=ebasic
                    a=add(eid,ename,ebasic)
                    print(Main.d)
                    print(a)
            elif ch==2:
                print("Im in search record")
            elif ch==3:
                print("Im in Delete record")
            elif ch==4:
                        print("Im in Edit record")
            elif ch==5:
                        print("Im in Display record")
            elif ch==6:
                print("Exit")
                break
            else:
                  print("Invalid choice !!")
m=Main()
m.menu()

