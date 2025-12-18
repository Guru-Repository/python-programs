from random import randint


def ran():
	return randint(1,50)

a=[]
for x in range(1000):
	a.append(ran())

for x in set(a):print x,a.count(x)


