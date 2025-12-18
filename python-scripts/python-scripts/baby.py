#write a baby class which behaves as below

class Baby(object):
    def __init__(self,name): # Constructor
        self.name=name
    def cry(self):
        print "I am crying"
    def laugh(self):
        print "Ha ha ha.."
    def hello(self):
        print "Hi I am",self.name

pinky=Baby('Haritha')
pinky.cry()
pinky.laugh()
pinky.hello()


