def getword():
        import random
        f=open('words.txt','r')
        line=random.choice(f.readlines())
        word=line.split('=')
        f.close()
        print(line)
        return word[0]


print(getword())

