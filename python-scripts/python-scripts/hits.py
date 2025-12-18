f=open(HourlyHits.txt,'r')
maxsize=0
largefile=''
for line in f:
	ts,filename,size=line.split(',')
	if maxsize < int(size):
		maxsize=int(size)
		largefile=filename

print maxsize, largefile
f.close()
