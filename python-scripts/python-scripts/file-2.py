f=open("words.txt","r+")

print f.tell()  #gives teh current position
print f.readline() #gives a line from file
print f.tell() #gives the current position
#f.seek(0,0) # moves the pointer to the beginning of file
print f.tell() #gives the current position
print f.readline() # reads line from file
f.close()
