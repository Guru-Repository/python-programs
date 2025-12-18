def getword():
        import random
        f=open('words.txt','r')
        line=random.choice(f.readlines())
        word=line.split('=')
        f.close()
        #print line
        return word[0]

def getindices(word,char):
	indices=[]
	for i,c in enumerate(word):
		if c==char:
			indices.append(i)
	return indices

#print getindices('cisco','c')

inputword=getword()
#print inputword

lives=4
guessword=list(inputword)
a=[]
x=1
while x<=len(guessword):
	a.append("_")
	x=x+1
print a

while lives>=0:
	if ((lives==0)):
		print "You have been Hanged"
	elif "_" in a:
		guesschar=raw_input("Enter your guess:\n")
		if guesschar in guessword:
			temp=getindices(word=inputword,char=guesschar)
        		#print temp	
			for temps in temp:
				a[temps]=guesschar
			print a
	else:
		print "Congratulations!!! You have WON"		
		break
	lives=lives-1
