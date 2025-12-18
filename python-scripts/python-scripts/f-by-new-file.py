f=open('words.txt','w')


f.write("This is line one\n")
f.close()
k=open('words.txt','r')
print k.read()
k.close()

