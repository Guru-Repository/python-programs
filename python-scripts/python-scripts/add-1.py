def sumdiff(x,y=10):
	return x+y, abs(x-y)
mysum,mydiff=sumdiff(20)
print mysum, mydiff

mysum,mydiff=sumdiff(20,100)
print mysum,mydiff
