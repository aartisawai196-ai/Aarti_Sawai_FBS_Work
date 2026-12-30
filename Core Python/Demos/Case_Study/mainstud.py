from studmanage import ManageStud
class Main:
    def Menu():
        ms=ManageStud
        while True:
            print("========Menu========")
            print('1. Add Student')
            print('2. Display Student')
            print('3. Search Student')
            print('4. Update Student')
            print('5. Delete Student')
            print('6. Exit')

            ch=int(input("Enter your choice !!"))

            if ch==1:
                ms.AddStudent()
            elif ch==2:
                ms.DisplayStudent()
            elif ch==3:
                ms.SeakrchStudent()
            elif ch==4:
                ms.UpdateStudent()
            elif ch==5:
                ms.DeleteStudent()
            elif ch==6:
                print("I am in Exit ")
                break
            else:
                print("OOPs  you have enterde Invalid choice")

m=Main
m.Menu()
