def abc(x,y,z,*args,**kwds):
	print x,y,z
	print args
	print kwds
abc(2,4,5,6,7,unit='metric',compute='area')
