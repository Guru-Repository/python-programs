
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
    @classmethod
    def get_empcount(self):
        print Employee._counter


class Trainee(Employee):
    pass


ramesh=Trainee('223','Ramesh','9876567890')
print type(ramesh)
ramesh.get_mobile()
ramesh.set_mobile('9845626389')
ramesh.get_mobile()

ramesh.get_empcount()
Employee.get_empcount()
#Employee.counter=87654
