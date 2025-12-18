b=[0,1,2,3,4,5,6,7,8]
while True:
	print b[0],b[1],b[2],'\n',b[3],b[4],b[5],'\n',b[6],b[7],b[8]

	Move=int(raw_input("Enter the number to be moved:"))

# Check if the move is valid

         
	moveposition=b.index(Move)
	Zeroposition=b.index(0)
	b[Zeroposition]=Move
	b[moveposition]=0

