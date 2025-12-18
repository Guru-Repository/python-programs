from datetime import datetime
start=datetime.now()
l=[]
for x in range(1000000):
	l.append(x**10)
end=datetime.now()
print end-start


