#Aufgabe 6 a)
def a():
	a = ('T', 'N', 'P', 'S')
	temp = a[1]
	a[1] = a[0]
	a[0] = temp
	print(a)
	## tupel object does not support item assignment##
	#Tupel ist immutable/nicht veränderbar#

#6 b)
def b():
	b = ['T','N','P','S']
	temp = b[1]
	b[1] = b[0]
	b[0] = temp
	print(b)
	#prints ['N', 'T', 'P', 'S']

#6 c)
def c():
	c = {'T','N','P','S'}
	temp = c[1]
	c[1] = c[0]
	c[0] = temp
	print(c)
	## Set is unordered, unchangeable##


a()
b()
c()