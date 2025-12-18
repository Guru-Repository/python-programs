a=[4,6,7,88,88,45,777]
b=[]
for x in a:
	b.append(x*x)

print b
print "Other way to do it"

c=[x*x for x in a]

print c


print "List filtering"

d=[]
for x in c:
	if x%3==0:
		d.append(x)

print d

print "Otherway to do it"

e=[x for x in c if x%3==0]

print e


