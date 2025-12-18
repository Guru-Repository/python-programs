
class Employee(object):
    company="Cisco"
    _counter=0
    def __init__(self,id,name,mobile): # Constructor
        self.id=id
        self.name=name
        self.mobile=mobile
        Employee._counter+=1
    def get_mobile(self):
        print self.mobile
    def set_mobile(self,mobile):
        self.mobile=mobile
    def get_salary(self,days):
        print 1000*days

class Trainee(Employee):
    def get_salary(self,days):
        print 100*days
    def emp_salary(self,days):
        super(Trainee,self).get_salary(days)

Suresh=Employee('223','Suresh','98666666')
ramesh=Trainee('223','Ramesh','9876567890')
ramesh.get_salary(25)
Suresh.get_salary(25)
ramesh.emp_salary(40)