def getindices(word,char):
	indices=[]
	for i,c in enumerate(word):
		if c==char:
			indices.append(i)
	return indices

print getindices('cisco','c')
