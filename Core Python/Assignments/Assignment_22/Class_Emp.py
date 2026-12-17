#create a class emp(eid,ename,basic)

class Emp:
    def __init__(self,eid,name,basic):
        self.eid=eid
        self.name=name
        self.basic=basic

    def __str__(self):
        return f'emp id={self.eid} emp name={self.name} emp basic={self.basic}'

e=Emp(101,'Aarti',500000)
print(e)


    