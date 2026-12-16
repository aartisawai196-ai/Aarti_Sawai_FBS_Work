# from hr import Hr
from dev import Dev

class EmployeeManage:
    empdetails={}
    def addEmp(self):
           emp=None
           eid=int(input('Enter emp id'))
           if eid in EmployeeManage.empdetails:
                  print("Employee Already exist")

           else:
                name=input("Enter Employee name")
                sal=float(input("Enter employee salary"))

                c=int(input("1.Hr\n 2.Dev"))
                if c==1:
                       com=float(input("Enter commission"))
                       emp=Hr(eid,name,sal,com)
                elif c==2:
                       bonus=float(input("Enter Bonus"))
                       emp=Dev(eid,name,sal,bonus)

                else:
                       print("invalid input")

                EmployeeManage.empdetails[eid]=emp
                print("Employee Added successfully")

                
    def displayEmp(self):
            for k,v in EmployeeManage.empdetails.items():
                   print(f'{k}:{v}')

    def searchEmp(self):
           eid=int(input("Enter Employee Id"))
           if eid in EmployeeManage.empdetails:
                  print(EmployeeManage.empdetails[eid])
           else:
                  print('Employee with this id is not found')
    def updateEmp(self):
        eid=int(input("Enter Employee Id"))
        if eid in EmployeeManage.empdetails:
               newname=input("Enter the updated name of Employee")
               EmployeeManage.empdetails[eid].setName(newname)
               print(f'Name updated Successfully')
    def deleteEmp(self):
           eid=int(input("Enter Employee Id"))
           if eid in EmployeeManage.empdetails:
                  print(f'Employee with this{eid} id is Deleted successfully')
                  del EmployeeManage.empdetails[eid]
           else:
                  print("Employee not Exists")
                  return

            


