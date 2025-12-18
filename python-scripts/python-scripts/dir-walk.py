import os
for (dirname, subdur, files) in os.walk('/Users/prevenka/python-scripts'):
	for myfile in files:
        	if myfile.endswith(".txt"):
			print os.path.join(dirname,myfile)
"""

if 'txt' in myfile:
if myfile.index('.txt', -1)>-1:
if myfile[-4:]=='.txt':
if myfile.split('.')[-1]=='txt':
if re.search('\.txt$',myfile):

"""


