f=open('words.txt','r')
mywords={}
for line in f:
     line=line.strip()   	
     if (len(line)>1) and (not line.startswith('#')):
	pos=line.index('=')
	word=line[:pos]
	meaning=line[pos+1:]
	mywords[word]=meaning
f.close()
print len(mywords)
print mywords

