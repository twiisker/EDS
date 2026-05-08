a = 1
b = 2

def x(a, c):		## a = 1, c = b = 2 #
	global b		## b now globally ##
	b = a + c 		## global b = 1 + 2 #
	print(a,b,c)	## a = 1, b = 3, c = 2 #

def y(c, d = 1):	# first (y(b)): c=b=3, d=1# #second (y(a, y(b))): c=a=1, d=0 uses return value from before#
	b = a + c 		# first b=1+3# 	# second b = 1+1, a==c#
	print(a,b,c,d)	# first(1 4 3 1)# #second(1 2 1 0) d=0#
	return a - d 	# first 1-1=0# 	# second 1-0=1 #

#1 2#
print(a,b)
#1 3 2#
x(a,b)
#1 3#
print(a,b)
#1 4 3 1#
#1 2 1 0#
y(a, y(b))
#1 3#
print(a,b)