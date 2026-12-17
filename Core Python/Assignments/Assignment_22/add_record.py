import Class_Emp
class add:
    def __init__(self,id,name,basic):
        self.id=id
        self.name=name
        self.basic=basic
    
    def __str__(self):
        return f'Employee Added successfully with empid{self.id}'
